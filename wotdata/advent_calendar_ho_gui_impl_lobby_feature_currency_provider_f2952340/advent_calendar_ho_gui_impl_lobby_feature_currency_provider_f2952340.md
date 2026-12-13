# advent_calendar_ho.gui.impl.lobby.feature.currency_provider runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.currency_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:03Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ANY_RESOURCE", 
    "CurrencyProvider", 
    "HOCurrencyProvider", 
    "IHolidayOpsController", 
    "absolute_import", 
    "dependency"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.ANY_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_adventController", 
    "fini", 
    "getBalance", 
    "getCodes", 
    "getCurrencies", 
    "getCurrency", 
    "getMax", 
    "getMaxBalance", 
    "getPrimary", 
    "icon", 
    "init", 
    "isEnough", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getBalance

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrency

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMaxBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getPrimary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.isEnough

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOCurrencyProvider__onBalanceUpdated", 
    "_hoController", 
    "fini", 
    "getBalance", 
    "icon", 
    "init", 
    "name"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.getBalance

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController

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

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCodes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getCurrency (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMax (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getMaxBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.getPrimary (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.isEnough (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.icon (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.CurrencyProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider._HOCurrencyProvider__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.icon (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.HOCurrencyProvider — INHERITS → advent_calendar.gui.impl.lobby.feature.currency_provider.CurrencyProvider (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.currency_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:25Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 79 relationships.
