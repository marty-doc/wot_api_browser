# gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:44Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattlePassUpgradeStyleTooltipView", 
    "BattlePassUpgradeStyleTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "getStyleForChapter", 
    "getSuitableText"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView._onLoading

- Kind: method
- Signature: (self, chapter, level, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapter", 
      "level"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getStyleId", 
    "getStyleName", 
    "getVehicles", 
    "setLevel", 
    "setStyleId", 
    "setStyleName", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getStyleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setStyleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setStyleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_upgrade_style_tooltip_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.getStyleForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.getSuitableText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "currentVehicle", 
      "formatVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 482, 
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

- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getStyleId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getStyleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setStyleId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setStyleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.BattlePassUpgradeStyleTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_upgrade_style_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:44Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
