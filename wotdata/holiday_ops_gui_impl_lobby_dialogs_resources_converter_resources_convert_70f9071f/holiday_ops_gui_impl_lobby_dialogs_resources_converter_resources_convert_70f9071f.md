# holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog runtime API

- Module: holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:47Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "HoResourceModel", 
    "IHolidayOpsController", 
    "IWalletController", 
    "NyMarketLackTheResTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceTooltip", 
    "ResourcesConvertDialogModel", 
    "ResourcesConvertDialogView", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.DialogButtons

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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_resource_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NyMarketLackTheResTooltip__hoController", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resourceType", 
      "price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_market_lack_the_res_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip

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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip._onLoading

- Kind: method
- Signature: (self, resourceType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip", 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIsWalletAvailable", 
    "getResourceFromType", 
    "getResourceToType", 
    "getResources", 
    "getResourcesType", 
    "onAccept", 
    "onCancel", 
    "resourceFrom", 
    "resourceTo", 
    "setIsWalletAvailable", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceFromType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceToType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceFrom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceTo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/resources_converter/resources_convert_dialog_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ResourcesConvertDialogView__fromResourceType", 
    "_ResourcesConvertDialogView__hoController", 
    "_ResourcesConvertDialogView__onBalanceUpdated", 
    "_ResourcesConvertDialogView__onWalletChanged", 
    "_ResourcesConvertDialogView__updateBalance", 
    "_ResourcesConvertDialogView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onLoading

- Kind: method
- Signature: (self, fromResourceType, fromValue, toResourceType, toValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fromResourceType", 
      "fromValue", 
      "toResourceType", 
      "toValue"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceFromType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceToType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceFrom (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceTo (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:47Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 112 relationships.
