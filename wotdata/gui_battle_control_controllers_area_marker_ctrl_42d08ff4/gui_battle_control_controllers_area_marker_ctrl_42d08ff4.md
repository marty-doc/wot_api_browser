# gui.battle_control.controllers.area_marker_ctrl runtime API

- Module: gui.battle_control.controllers.area_marker_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:01Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.area_marker_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AreaMarkersController", 
    "BATTLE_CTRL_ID", 
    "BaseMarkerController", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_isMarkerActuallyVisibleImpl", 
    "_tickUpdate", 
    "getControllerID", 
    "getPluginID", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "sessionProvider", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
  ]
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._isMarkerActuallyVisibleImpl

- Kind: method
- Signature: (self, marker, distanceToArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "distanceToArea"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getPluginID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.isMarkerActuallyVisible

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/area_marker_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_UPDATE_TICK_LENGTH", 
    "_attachGUIToMarkers", 
    "_checkGlobalVisibilityForMarker", 
    "_checkInitedPlugin", 
    "_clear", 
    "_handleGUIVisibility", 
    "_tickUpdate", 
    "addMarker", 
    "allMarkers", 
    "allMarkersID", 
    "checkStartTimer", 
    "checkStopTimer", 
    "createMarker", 
    "getMarkerById", 
    "getPluginID", 
    "hideMarkers", 
    "hideMarkersById", 
    "init", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "removeMarker", 
    "setMarkerMatrix", 
    "showMarkers", 
    "showMarkersById", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._attachGUIToMarkers

- Kind: method
- Signature: (self, markerID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkGlobalVisibilityForMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkInitedPlugin

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.addMarker

- Kind: method
- Signature: (self, marker, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkersID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController"
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStartTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStopTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "matrix", 
      "markerType", 
      "targetID", 
      "entity", 
      "clazz", 
      "visible", 
      "bitMask"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "<default:__builtin__.type>", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getMarkerById

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getPluginID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkersById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.isMarkerActuallyVisible

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unblock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkersById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "unblock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.area_marker_ctrl._logger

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

### gui.battle_control.controllers.area_marker_ctrl.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._isMarkerActuallyVisibleImpl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController._tickUpdate (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.getPluginID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.removeAllMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._attachGUIToMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkGlobalVisibilityForMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._checkInitedPlugin (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._clear (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController._tickUpdate (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.addMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStartTimer (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.checkStopTimer (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.createMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getMarkerById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.getPluginID (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.hideMarkersById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.init (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeAllMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.removeMarker (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.setMarkerMatrix (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkers (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.showMarkersById (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.start (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.stop (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkers (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController.allMarkersID (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.BaseMarkerController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.area_marker_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.area_marker_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.area_marker_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.area_marker_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.area_marker_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:01Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 77 relationships.
