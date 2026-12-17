# gui.impl.optimization_manager runtime API

- Module: gui.impl.optimization_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:04Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl.optimization_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_APPLICATION_SCALE", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GraphicsOptimizationManager", 
    "IGraphicsOptimizationController", 
    "ShowingStatus", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "rescaleRectBounds"
  ]
}

### gui.impl.optimization_manager.DEFAULT_APPLICATION_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.optimization_manager.EVENT_BUS_SCOPE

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

### gui.impl.optimization_manager.GameEvent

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

### gui.impl.optimization_manager.GraphicsOptimizationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GraphicsOptimizationManager__addWindowListeners", 
    "_GraphicsOptimizationManager__handleGuiVisibility", 
    "_GraphicsOptimizationManager__invalidateRectangles", 
    "_GraphicsOptimizationManager__isOptimizationAvailable", 
    "_GraphicsOptimizationManager__isOptimizationEnabled", 
    "_GraphicsOptimizationManager__onAppResolutionChanged", 
    "_GraphicsOptimizationManager__onSettingsChanged", 
    "_GraphicsOptimizationManager__onWindowPositionChanged", 
    "_GraphicsOptimizationManager__onWindowShowingStatusChanged", 
    "_GraphicsOptimizationManager__onWindowSizeChanged", 
    "_GraphicsOptimizationManager__optimizationController", 
    "_GraphicsOptimizationManager__removeWindowListeners", 
    "fini", 
    "init", 
    "switchOptimizationEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged

- Kind: method
- Signature: (self, uniqueID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged

- Kind: method
- Signature: (self, uniqueID, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager.init

- Kind: method
- Signature: (self, windowsManager, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "windowsManager", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.GraphicsOptimizationManager.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.GraphicsOptimizationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/optimization_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getConfig", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "onSettingsChanged", 
    "onUiVisibilityToggled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optimizationId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.IGraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationId, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.optimization_manager.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optimizationId", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.optimization_manager.ShowingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.optimization_manager.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.optimization_manager._logger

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

### gui.impl.optimization_manager.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.optimization_manager.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.optimization_manager.rescaleRectBounds

- Kind: function
- Signature: (scale, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "scale", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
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

- gui.impl.optimization_manager.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.optimization_manager.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager.fini (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager.init (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — DECLARES_METHOD → gui.impl.optimization_manager.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.impl.optimization_manager.GraphicsOptimizationManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — DECLARES_METHOD → gui.impl.optimization_manager.IGraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.impl.optimization_manager.IGraphicsOptimizationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.optimization_manager.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.optimization_manager.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.optimization_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.optimization_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.optimization_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:04Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
