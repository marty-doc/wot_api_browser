# gui.impl.lobby.mapbox.map_box_awards_view runtime API

- Module: gui.impl.lobby.mapbox.map_box_awards_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:59Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mapbox.map_box_awards_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LobbyNotificationWindow", 
    "MapBoxAwardsView", 
    "MapBoxAwardsViewModel", 
    "MapBoxAwardsViewWindow", 
    "MapBoxSounds", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "getMapboxBonusPacker", 
    "getMapboxRewardTooltip", 
    "getMapboxViewSoundSpace", 
    "packMapboxRewardModelAndTooltip", 
    "playSound"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MapBoxAwardsView__numBattles", 
    "_MapBoxAwardsView__reward", 
    "_MapBoxAwardsView__tooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/map_box_awards_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/map_box_awards_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView"
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getBattlesNumber", 
    "getRewardsType", 
    "rewards", 
    "setBattlesNumber"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_awards_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getBattlesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_awards_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_awards_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel"
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.setBattlesNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_awards_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl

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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings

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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings", 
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

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

### gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings"
}

### gui.impl.lobby.mapbox.map_box_awards_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_bonus_packers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxRewardTooltip

- Kind: function
- Signature: (event, tooltipData, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "event", 
      "tooltipData", 
      "parentWindow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.getMapboxViewSoundSpace

- Kind: function
- Signature: (enterEvent=, exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enterEvent", 
      "exitEvent"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/sound.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.packMapboxRewardModelAndTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "rewardsList", 
      "bonusList", 
      "packer", 
      "numBattles", 
      "tooltipsList"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_bonus_packers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mapbox.map_box_awards_view.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mapbox/sound.py", 
    "first_line": 31, 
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

- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getBattlesNumber (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.setBattlesNumber (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsViewWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxAwardsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.MapBoxSounds — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.map_box_awards_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.map_box_awards_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:59Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 40 relationships.
