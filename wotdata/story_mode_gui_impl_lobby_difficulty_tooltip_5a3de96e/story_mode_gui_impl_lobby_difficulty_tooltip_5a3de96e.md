# story_mode.gui.impl.lobby.difficulty_tooltip runtime API

- Module: story_mode.gui.impl.lobby.difficulty_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:11Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.difficulty_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DifficultyTooltip", 
    "MissionDifficultyTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip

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

### story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/lobby/difficulty_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip"
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDifficulty", 
    "getIsAutoCompleteCondition", 
    "getIsLocked", 
    "getIsSelected", 
    "setDifficulty", 
    "setIsAutoCompleteCondition", 
    "setIsLocked", 
    "setIsSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getDifficulty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsAutoCompleteCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setDifficulty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsAutoCompleteCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_difficulty_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl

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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings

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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings", 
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

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings"
}

### story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.DifficultyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsAutoCompleteCondition (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.getIsSelected (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsAutoCompleteCondition (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel.setIsSelected (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.MissionDifficultyTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_METHOD → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — DECLARES_PROPERTY → story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:11Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 37 relationships.
