# gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view runtime API

- Module: gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:48Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EntryPointTooltipView", 
    "EntryPointTooltipViewModel", 
    "ILiveOpsWebEventsController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EntryPointTooltipView__liveOpsWebEventsController", 
    "_EntryPointTooltipView__state", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/entry_point_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getEventEndDate", 
    "getEventStartDate", 
    "setEventEndDate", 
    "setEventStartDate"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_tooltip_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_tooltip_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_tooltip_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/live_ops_web_events/entry_point_tooltip_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl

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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings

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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings", 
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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventEndDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventStartDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventEndDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventStartDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:48Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 54 relationships.
