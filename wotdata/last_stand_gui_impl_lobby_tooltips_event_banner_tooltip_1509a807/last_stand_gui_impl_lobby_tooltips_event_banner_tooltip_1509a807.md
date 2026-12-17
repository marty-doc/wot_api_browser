# last_stand.gui.impl.lobby.tooltips.event_banner_tooltip runtime API

- Module: last_stand.gui.impl.lobby.tooltips.event_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:01Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EventBannerTooltipView", 
    "EventBannerViewModel", 
    "ILSController", 
    "PERFORMANCE_MAP", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBannerTooltipView__performanceRisk", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/event_banner_tooltip.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDate", 
    "getEndDate", 
    "getPerformanceRisk", 
    "onClick", 
    "setDate", 
    "setEndDate", 
    "setPerformanceRisk"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getPerformanceRisk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setPerformanceRisk

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/event_banner_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController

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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl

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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings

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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings", 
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

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getPerformanceRisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setPerformanceRisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:01Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 61 relationships.
