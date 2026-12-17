# gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view runtime API

- Module: gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:26Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleMattersFilterPopoverView", 
    "BattleMattersFilterPopoverViewModel", 
    "FilterControlViewModel", 
    "PopOverViewImpl", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "absolute_import", 
    "iteritems"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleMattersFilterPopoverView__filters", 
    "_BattleMattersFilterPopoverView__updateCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_changeVMValue", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "_updateFilter", 
    "onToggleFilter", 
    "updateFilterFromOutside", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._changeVMValue

- Kind: method
- Signature: (self, vm, valuesDict, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vm", 
      "valuesDict", 
      "valueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._updateFilter

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.onToggleFilter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.updateFilterFromOutside

- Kind: method
- Signature: (self, changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/popovers/battle_matters_filter_popover_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARG_CONTROL_NATION", 
    "ARG_CONTROL_TYPE", 
    "_initialize", 
    "getNations", 
    "getNationsType", 
    "getTypes", 
    "getTypesType", 
    "onToggleFilter", 
    "setNations", 
    "setTypes"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setNations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setTypes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/battle_matters_filter_popover_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getName", 
    "setIsSelected", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/filter_control_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/filter_control_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/filter_control_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/filter_control_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/popovers/filter_control_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings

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

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings", 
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

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings"
}

### gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNations (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getNationsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.getTypesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setNations (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel.setTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._changeVMValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView._updateFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.onToggleFilter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.updateFilterFromOutside (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.BattleMattersFilterPopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.getName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel.setName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.FilterControlViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.popovers.battle_matters_filter_popover_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:26Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
