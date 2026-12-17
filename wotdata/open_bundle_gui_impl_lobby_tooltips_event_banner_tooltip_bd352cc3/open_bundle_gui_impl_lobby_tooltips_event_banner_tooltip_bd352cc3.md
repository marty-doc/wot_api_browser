# open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip runtime API

- Module: open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:36Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EventBannerTooltip", 
    "EventBannerTooltipModel", 
    "IOpenBundleController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBannerTooltip__openBundle", 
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

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/tooltips/event_banner_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getBundleType", 
    "getTimeLeft", 
    "setBundleType", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getBundleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setBundleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/event_banner_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings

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

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings", 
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

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:36Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 50 relationships.
