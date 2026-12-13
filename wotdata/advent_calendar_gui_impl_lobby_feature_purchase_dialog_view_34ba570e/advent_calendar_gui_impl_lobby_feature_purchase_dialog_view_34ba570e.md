# advent_calendar.gui.impl.lobby.feature.purchase_dialog_view runtime API

- Module: advent_calendar.gui.impl.lobby.feature.purchase_dialog_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:20Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AdventCalendarSimpleTooltip", 
    "BasePurchaseDialogView", 
    "CurrencyInfo", 
    "CurrencyProvider", 
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "IAdventCalendarController", 
    "IWalletController", 
    "PurchaseData", 
    "PurchaseDialogModel", 
    "PurchaseDialogView", 
    "R", 
    "TViewModel", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip._onLoading

- Kind: method
- Signature: (self, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BasePurchaseDialogView__adventController", 
    "_BasePurchaseDialogView__onBalanceUpdated", 
    "_BasePurchaseDialogView__onSettingsChanged", 
    "_BasePurchaseDialogView__onWalletStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_finalize", 
    "_getAdditionalData", 
    "_getEvents", 
    "_onAccept", 
    "_onClose", 
    "_onLoading", 
    "_setCurrency", 
    "_updatePrice", 
    "_wallet", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurrencyInfo(code, value, tooltipId)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code", 
    "tooltipId", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.code

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.tooltipId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider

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

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getBalance

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrency

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMaxBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getPrimary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.isEnough

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController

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

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PurchaseData(dayId, resourceStr)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dayId", 
    "resourceStr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PurchaseData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PurchaseData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.dayId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.resourceStr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getBalanceCurrencyValue", 
    "getCurrencyTooltipId", 
    "getCurrentResource", 
    "getDayId", 
    "getIsWalletAvailable", 
    "getNotEnoughResource", 
    "getPrice", 
    "onAccept", 
    "onCancel", 
    "setBalanceCurrencyValue", 
    "setCurrencyTooltipId", 
    "setCurrentResource", 
    "setDayId", 
    "setIsWalletAvailable", 
    "setNotEnoughResource", 
    "setPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalanceCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrencyTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrentResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getNotEnoughResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalanceCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrencyTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrentResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setNotEnoughResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getEvents", 
    "_updatePrice", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent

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

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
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

- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.code (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.tooltipId (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.value (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCodes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrencies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMax (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMaxBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getPrimary (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.isEnough (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.name (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isSyncing (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.status (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.dayId (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.resourceStr (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrentResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getNotEnoughResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrentResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setNotEnoughResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — INHERITS → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:20Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 133 relationships.
