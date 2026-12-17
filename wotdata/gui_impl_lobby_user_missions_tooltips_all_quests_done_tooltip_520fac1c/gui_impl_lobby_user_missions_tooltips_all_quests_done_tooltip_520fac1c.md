# gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip runtime API

- Module: gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:30Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AllQuestsDoneTooltip", 
    "AllQuestsDoneTooltipModel", 
    "EventInfoModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip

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
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/all_quests_done_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/all_quests_done_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip"
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getCountdown", 
    "setCountdown"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/all_quests_done_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/all_quests_done_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/all_quests_done_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl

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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings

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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings", 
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

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings"
}

### gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.AllQuestsDoneTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.all_quests_done_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:30Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 41 relationships.
