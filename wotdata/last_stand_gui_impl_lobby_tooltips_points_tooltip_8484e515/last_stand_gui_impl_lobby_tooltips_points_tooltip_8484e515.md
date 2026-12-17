# last_stand.gui.impl.lobby.tooltips.points_tooltip runtime API

- Module: last_stand.gui.impl.lobby.tooltips.points_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:03Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tooltips.points_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ILSController", 
    "ILSShopController", 
    "PointsTooltipView", 
    "PointsTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "first"
  ]
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "checkIsEnoughBundles", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "isEnabled", 
    "keyBundles", 
    "onBundlesUpdated", 
    "onShopSettingsUpdated", 
    "purchaseBundle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.checkIsEnoughBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getBundleByID

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getProgressPointsInBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getPurchaseCount

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.keyBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.purchaseBundle

- Kind: method
- Signature: (self, bundleID, int)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "int"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/points_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBundleKey", 
    "getEffective", 
    "getEndDate", 
    "getIsPostBattle", 
    "getMissionDaily", 
    "getObelisk", 
    "getVehicleDaily", 
    "setBundleKey", 
    "setEffective", 
    "setEndDate", 
    "setIsPostBattle", 
    "setMissionDaily", 
    "setObelisk", 
    "setVehicleDaily"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getBundleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getEffective

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getIsPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getMissionDaily

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getObelisk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getVehicleDaily

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setBundleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setEffective

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setIsPostBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setMissionDaily

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setObelisk

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setVehicleDaily

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/points_tooltip_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl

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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings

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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings", 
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

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.points_tooltip.first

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.keyBundles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ILSShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getBundleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getEffective (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getIsPostBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getMissionDaily (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getObelisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.getVehicleDaily (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setBundleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setEffective (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setIsPostBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setMissionDaily (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setObelisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel.setVehicleDaily (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.PointsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.points_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.points_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:03Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
