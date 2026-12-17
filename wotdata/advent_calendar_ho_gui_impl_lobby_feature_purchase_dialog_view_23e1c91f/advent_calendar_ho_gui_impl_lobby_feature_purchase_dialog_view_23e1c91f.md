# advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:13Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BasePurchaseDialogView", 
    "DialogButtons", 
    "HOCurrency", 
    "IHolidayOpsController", 
    "PurchaseDialogModel", 
    "PurchaseDialogView", 
    "R", 
    "Resource", 
    "ResourceBalancePanel", 
    "ResourceModel", 
    "ResourceTooltip", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showLootBoxEntry", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBalancePluginPath", 
    "getDayId", 
    "getIsWalletAvailable", 
    "getResourcesType", 
    "onAccept", 
    "onCancel", 
    "onSwitchToBoxes", 
    "resources", 
    "setBalancePluginPath", 
    "setDayId", 
    "setIsWalletAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalancePluginPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.resources

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalancePluginPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/purchase_dialog_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_PurchaseDialogView__hoController", 
    "_PurchaseDialogView__onOpenBoxes", 
    "_PurchaseDialogView__onSwitchResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getChildComponents", 
    "_getEvents", 
    "_updatePrice", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onOpenBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onSwitchResource

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AMBER", 
    "ANYRESOURCE", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getTooltipContentId", 
    "getType", 
    "setTooltipContentId", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/view_models/views/lobby/components/resource.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/resource_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view._logger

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.showLootBoxEntry

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalancePluginPath (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalancePluginPath (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.resources (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onSwitchResource (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView — INHERITS → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getTooltipContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setTooltipContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:13Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 147 relationships.
