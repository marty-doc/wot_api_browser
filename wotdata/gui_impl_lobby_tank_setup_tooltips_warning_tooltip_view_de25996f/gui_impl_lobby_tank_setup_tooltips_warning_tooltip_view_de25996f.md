# gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view runtime API

- Module: gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:54Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WarningTooltipView", 
    "WarningTooltipViewModel", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl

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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings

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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView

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

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView._onLoading

- Kind: method
- Signature: (self, reason, isCritical, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "isCritical"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tooltips/warning_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView"
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsCritical", 
    "getReason", 
    "setIsCritical", 
    "setReason"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tooltips/warning_tooltip_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.getIsCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tooltips/warning_tooltip_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.getReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tooltips/warning_tooltip_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.setIsCritical

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tooltips/warning_tooltip_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.setReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tooltips/warning_tooltip_view_model.py", 
    "first_line": 35, 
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

- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.getIsCritical (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.getReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.setIsCritical (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel.setReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view.WarningTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tooltips.warning_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:54Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
