# holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:39Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HOSurpriseBannerTooltip", 
    "HoSurpriseBannerTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip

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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_surprise_banner_tooltip.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsActiveState", 
    "setIsActiveState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_surprise_banner_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel.getIsActiveState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_surprise_banner_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel.setIsActiveState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_surprise_banner_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl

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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings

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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HOSurpriseBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel.getIsActiveState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel.setIsActiveState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.HoSurpriseBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_surprise_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:39Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 69 relationships.
