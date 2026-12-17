# gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:12Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GameEvent", 
    "LOG_DEBUG", 
    "VehicleMessages", 
    "_VEHICLE_STYLE_FORMATTER", 
    "absolute_import", 
    "fading_messages", 
    "g_critMemHandler", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleMessages__formatEntity", 
    "_VehicleMessages__handleMemoryCriticalMessage", 
    "_VehicleMessages__handleScreenShotMade", 
    "_VehicleMessages__onShowVehicleMessageByCode", 
    "_VehicleMessages__onShowVehicleMessageByKey", 
    "_addGameListeners", 
    "_dispose", 
    "_getPlayerInfo", 
    "_populate", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "postfix", 
      "entityID", 
      "extra", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages._VEHICLE_STYLE_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.g_critMemHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_MemoryCriticalController__loweredSettings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__selfCheckInProgress", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onMemCrit", 
      "type": "Event.Event"
    }, 
    {
      "name": "_MemoryCriticalController__messages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__needReboot", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_memoryLogger", 
      "type": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
    }
  ], 
  "class": "MemoryCriticalController.MemoryCriticalController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages — EXPOSES_RUNTIME_INSTANCE → MemoryCriticalController.MemoryCriticalController (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:12Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
