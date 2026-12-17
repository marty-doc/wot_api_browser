# advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view runtime API

- Module: advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:58Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AdventCalendarSimpleTooltip", 
    "R", 
    "SimpleTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "createAdventCalendarSimpleTooltip", 
    "json"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip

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
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip._onLoading

- Kind: method
- Signature: (self, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "payload"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_simple_tooltip_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getPayload", 
    "setPayload"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/simple_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel.getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/simple_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel.setPayload

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/tooltips/simple_tooltip_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl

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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings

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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings", 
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

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.createAdventCalendarSimpleTooltip

- Kind: function
- Signature: (header, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_simple_tooltip_view.py", 
    "first_line": 27, 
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

- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.AdventCalendarSimpleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel.getPayload (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel.setPayload (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.SimpleTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_simple_tooltip_view — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:58Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
