# gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:06Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DismissedToggleTooltip", 
    "DismissedToggleTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "setTankmanRestoreInfo"
  ]
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.tankman_restore_info.TankmanRestoreInfo"
  ]
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/dismissed_toggle_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings", 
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

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.setTankmanRestoreInfo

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

- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.tankman_restore_info.TankmanRestoreInfo (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.DismissedToggleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.dismissed_toggle_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:06Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 30 relationships.
