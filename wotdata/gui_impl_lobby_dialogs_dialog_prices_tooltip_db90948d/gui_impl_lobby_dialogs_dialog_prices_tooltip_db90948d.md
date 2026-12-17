# gui.impl.lobby.dialogs.dialog_prices_tooltip runtime API

- Module: gui.impl.lobby.dialogs.dialog_prices_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:30Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.dialog_prices_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DialogPricesTooltip", 
    "DialogPricesTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip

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
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip.setData

- Kind: method
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "valueMainCost", 
      "iconMainCost", 
      "labelMainCost", 
      "valueAdditionalCost", 
      "iconAdditionalCost", 
      "labelAdditionalCost", 
      "totalCost", 
      "labelTotalCost"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/dialog_prices_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip"
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIconAdditionalCost", 
    "getIconMainCost", 
    "getLabelAdditionalCost", 
    "getLabelMainCost", 
    "getLabelTotalCost", 
    "getTotalCost", 
    "getValueAdditionalCost", 
    "getValueMainCost", 
    "setIconAdditionalCost", 
    "setIconMainCost", 
    "setLabelAdditionalCost", 
    "setLabelMainCost", 
    "setLabelTotalCost", 
    "setTotalCost", 
    "setValueAdditionalCost", 
    "setValueMainCost"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getIconAdditionalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getIconMainCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelAdditionalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelMainCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelTotalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getTotalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getValueAdditionalCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getValueMainCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setIconAdditionalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setIconMainCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelAdditionalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelMainCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelTotalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setTotalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setValueAdditionalCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setValueMainCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/dialog_prices_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl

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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings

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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings", 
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

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings"
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings"
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings"
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings"
}

### gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getIconAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getIconMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getLabelTotalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getTotalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getValueAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.getValueMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setIconAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setIconMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setLabelTotalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setTotalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setValueAdditionalCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel.setValueMainCost (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip.setData (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.DialogPricesTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.dialog_prices_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:30Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 45 relationships.
