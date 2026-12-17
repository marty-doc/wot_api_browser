# gui.impl.lobby.prestige.prestige_level_grades_tooltip_view runtime API

- Module: gui.impl.lobby.prestige.prestige_level_grades_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:09Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EliteLevelGradesTooltipModel", 
    "PrestigeEmblemModel", 
    "PrestigeLevelGradesTooltipView", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "fillPrestigeEmblemModel", 
    "getSortedGrades", 
    "getVehiclePrestige"
  ]
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getCurrentLevel", 
    "getEmblems", 
    "getEmblemsType", 
    "setCurrentLevel", 
    "setEmblems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getEmblems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getEmblemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.setEmblems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/tooltips/elite_level_grades_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getGrade", 
    "getLevel", 
    "getType", 
    "setGrade", 
    "setLevel", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getGrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setGrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/prestige/prestige_emblem_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView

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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView._onLoading

- Kind: method
- Signature: (self, vehIntCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/prestige/prestige_level_grades_tooltip_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl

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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings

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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings"
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "level", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.getSortedGrades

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

### gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.getVehiclePrestige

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

- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getEmblems (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.getEmblemsType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel.setEmblems (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.EliteLevelGradesTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getGrade (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.getType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setGrade (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel.setType (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeEmblemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.PrestigeLevelGradesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.prestige.prestige_level_grades_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:09Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 42 relationships.
