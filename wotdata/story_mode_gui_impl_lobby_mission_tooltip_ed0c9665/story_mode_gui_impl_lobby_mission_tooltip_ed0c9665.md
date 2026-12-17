# story_mode.gui.impl.lobby.mission_tooltip runtime API

- Module: story_mode.gui.impl.lobby.mission_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:12Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.mission_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LOG_ERROR", 
    "MissionSelectionTooltipModel", 
    "MissionTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

### story_mode.gui.impl.lobby.mission_tooltip.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleDescription", 
    "getVehicleIcon", 
    "getVehicleName", 
    "setVehicleDescription", 
    "setVehicleIcon", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_selection_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip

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
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl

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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings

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

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings", 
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

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_METHOD → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:12Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 37 relationships.
