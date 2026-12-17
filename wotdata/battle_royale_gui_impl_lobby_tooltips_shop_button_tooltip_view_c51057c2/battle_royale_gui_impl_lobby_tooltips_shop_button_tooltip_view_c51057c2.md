# battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:42Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "R", 
    "ShopButtonTooltipView", 
    "ShopButtonTooltipViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "setEventInfo"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView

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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/shop_button_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getEventInfoType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/shop_button_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/shop_button_tooltip_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags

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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl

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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings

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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings", 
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

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.setEventInfo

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ShopButtonTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags.getViewType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.shop_button_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:42Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
