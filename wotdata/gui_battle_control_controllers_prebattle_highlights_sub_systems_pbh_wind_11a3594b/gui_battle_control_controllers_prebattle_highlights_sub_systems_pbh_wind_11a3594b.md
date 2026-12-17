# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:29Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BasePbhSubSystem", 
    "DefaultFadingCover", 
    "EVENT_BUS_SCOPE", 
    "FadeManager", 
    "FadingCoverWindow", 
    "GameEvent", 
    "PbhWindowHandler", 
    "PrebattleHighlightsEventLogger", 
    "WindowLayer", 
    "Windowing", 
    "_PreloadedFadeManager", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "g_eventBus", 
    "getPrebattleHighlightsWindow", 
    "logging", 
    "typing", 
    "wg_async"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fadingCompleteHandler", 
    "_finalize", 
    "_onComplete", 
    "_onLoading", 
    "fadeIn", 
    "fadeOut", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.impl.common.fade_manager.ICover"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._fadingCompleteHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeIn

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeOut

- Kind: method
- Signature: (self, onComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_appLoader", 
    "_bringToFront", 
    "_coverFactory", 
    "_currentWindow", 
    "_doHide", 
    "_doShow", 
    "_gui", 
    "_isDestroyed", 
    "_layer", 
    "_semaphore", 
    "_transit", 
    "_windowStatusChanged", 
    "destroy", 
    "hide", 
    "hideImmediately", 
    "isAnimating", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._bringToFront

- Kind: method
- Signature: (self, framesLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "framesLeft"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doHide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doShow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._transit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._windowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hide

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.isAnimating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cover", 
    "_preloaded", 
    "fadeIn", 
    "fadeOut", 
    "preload"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow._cover

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeIn

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeOut

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PbhWindowHandler__handleBattleLoading", 
    "_PbhWindowHandler__onPBHWindowReady", 
    "_PbhWindowHandler__onWindowAccessibilityChanged", 
    "_PbhWindowHandler__preload", 
    "clear", 
    "forceStopFlow", 
    "inFade", 
    "isReady", 
    "preload", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "toggleFadeManager", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAccessible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.forceStopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.inFade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.toggleFadeManager

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logSkipViewingEvent", 
    "logStartViewingAction", 
    "logStopViewingAction", 
    "logUnfocusClientEvent", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logSkipViewingEvent

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStartViewingAction

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStopViewingAction

- Kind: method
- Signature: (self, viewStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logUnfocusClientEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/prebattle_highlights/loggers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doShow", 
    "hideImmediately", 
    "preload"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.FadeManager"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager._doShow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.hideImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_window_handler.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.getPrebattleHighlightsWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/utils.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.BasePbhSubSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeIn (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.DefaultFadingCover — INHERITS → gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._bringToFront (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doHide (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._doShow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._transit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hide (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.hideImmediately (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.show (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager.isAnimating (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadeManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeIn (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.fadeOut (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow._cover (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.FadingCoverWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler._PbhWindowHandler__preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.forceStopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.toggleFadeManager (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler.inFade (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PbhWindowHandler — INHERITS → gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logSkipViewingEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStartViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logStopViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.logUnfocusClientEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.PrebattleHighlightsEventLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager._doShow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.hideImmediately (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler._PreloadedFadeManager — INHERITS → gui.impl.common.fade_manager.FadeManager (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler — IMPORTS → Windowing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_window_handler — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:29Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
