# frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:48Z
- Symbols: 357
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "AUTOCOMMIT_COMMAND_NAMES", 
    "BASE_CMD_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BaseMarker", 
    "BigWorld", 
    "ChatCommunicationComponent", 
    "DefaultMarkerSubType", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_CONSTS", 
    "EPIC_NOTIFICATION", 
    "EntityInFocusData", 
    "FrontlineMarkersManager", 
    "FrontlineMissionsPlugin", 
    "FrontlineRespawnableVehicleMarkerPlugin", 
    "FrontlineVehicleMarkerPlugin", 
    "HeadquartersPlugin", 
    "IBattleSessionProvider", 
    "INVALID_COMMAND_ID", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "IVehiclesAndPositionsController", 
    "LOG_ERROR", 
    "MarkerType", 
    "MarkersManager", 
    "Matrix", 
    "PLAYER_GUI_PROPS", 
    "PROGRESS_CIRCLE_TYPE", 
    "ReplyStateForMarker", 
    "SectorBasesPlugin", 
    "SectorWarningPlugin", 
    "SectorWaypointsPlugin", 
    "StepRepairPointPlugin", 
    "VEHICLE_HIT_FLAGS", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "WARNING_TYPE", 
    "WGClampMP", 
    "WGTerrainMP", 
    "_ACTIONS", 
    "_ALLY_OWNER", 
    "_EMPTY_MARKER_BOUNDS", 
    "_EMPTY_MARKER_INNER_BOUNDS", 
    "_ENEMY_OWNER", 
    "_EPIC_BASE", 
    "_EVENT_ID", 
    "_HEADQUARTERS_BOUNDS", 
    "_HEADQUARTERS_BOUNDS_MIN_SCALE", 
    "_INNER_HEADQUARTERS_BOUNDS", 
    "_INNER_SECTOR_BASES_BOUNDS", 
    "_MAX_CULL_DISTANCE", 
    "_MEDIUM_MARKER_MIN_SCALE", 
    "_NEAR_MARKER_CULL_DISTANCE", 
    "_SECTOR_BASES_BOUNDS", 
    "_SECTOR_BASES_BOUNDS_MIN_SCALE", 
    "_SMALL_MARKER_MIN_SCALE", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "markers", 
    "plugins", 
    "settings", 
    "time_utils", 
    "viewitems", 
    "viewvalues"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveCommandID", 
    "getBoundCheckEnabled", 
    "getOwningTeam", 
    "setActiveCommandID", 
    "setBoundCheckEnabled", 
    "setOwningTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getActiveCommandID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getBoundCheckEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getOwningTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setActiveCommandID

- Kind: method
- Signature: (self, commandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setBoundCheckEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setOwningTeam

- Kind: method
- Signature: (self, owningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owningTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_checkNextState", 
    "_getMarkerFromTargetID", 
    "_onReplyFeedbackReceived", 
    "_setActiveState", 
    "_setMarkerReplied", 
    "_setMarkerRepliesAndCheckState", 
    "_setMarkerReplyCount", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._checkNextState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setActiveState

- Kind: method
- Signature: (self, marker, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerReplied

- Kind: method
- Signature: (self, marker, isReplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "isReplied"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerRepliesAndCheckState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "count", 
      "isTargetForPlayer", 
      "checkState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerReplyCount

- Kind: method
- Signature: (self, marker, replyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "replyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.DefaultMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_NOTIFICATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_ACTIVE", 
    "END_GAME", 
    "GENERAL_APPEARED", 
    "HQ_ACTIVE", 
    "HQ_BATTLE_START", 
    "HQ_DESTROYED", 
    "HQ_UNDER_ATTACK", 
    "OVERTIME", 
    "RANK_CHANGE", 
    "RETREAT", 
    "RETREAT_SUCCESSFUL", 
    "SPECIFIC_TIME", 
    "ZONE_CAPTURED", 
    "ZONE_CONTESTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EntityInFocusData(isInFocus, entityTypeInFocus)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityTypeInFocus", 
    "isInFocus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EntityInFocusData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EntityInFocusData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData.entityTypeInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData.isInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FrontlineMarkersManager__onRespawnScreenVisibilityChanged", 
    "_setupPlugins", 
    "sessionProvider", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager._FrontlineMarkersManager__onRespawnScreenVisibilityChanged

- Kind: method
- Signature: (self, isRespawnScreenVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRespawnScreenVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getAnyMarkerRepliedByPlayer", 
    "_isInFreeSpectatorMode", 
    "_onNearestObjectiveChanged", 
    "_onPlayerMissionReset", 
    "_onPlayerMissionUpdated", 
    "_onSpectatorModeChanged", 
    "_onVehicleDeployed", 
    "_updateHighlight", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._getAnyMarkerRepliedByPlayer

- Kind: method
- Signature: (markerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onNearestObjectiveChanged

- Kind: method
- Signature: (self, objID, objDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objID", 
      "objDistance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onPlayerMissionReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, additionalDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mission", 
      "additionalDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onSpectatorModeChanged

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onVehicleDeployed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._updateHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_hideVehicleMarker", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_plugins.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_plugins.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMarkerStatusPriority"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority

- Kind: method
- Signature: (self, markerState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_plugins.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_HeadquartersPlugin__activateDestructibleMarker", 
    "_HeadquartersPlugin__clazz", 
    "_HeadquartersPlugin__doAttentionToHQ", 
    "_HeadquartersPlugin__entitiesDamageType", 
    "_HeadquartersPlugin__getMarkerMatrix", 
    "_HeadquartersPlugin__getVehicleDamageType", 
    "_HeadquartersPlugin__hqMissionActive", 
    "_HeadquartersPlugin__isHQBattle", 
    "_HeadquartersPlugin__makeMarkerSticky", 
    "_HeadquartersPlugin__onDestructibleEntityAdded", 
    "_HeadquartersPlugin__onDestructibleEntityHealthChanged", 
    "_HeadquartersPlugin__onDestructibleEntityRemoved", 
    "_HeadquartersPlugin__onDestructibleEntityStateChanged", 
    "_HeadquartersPlugin__onHQInFocus", 
    "_HeadquartersPlugin__onMinimapFeedbackReceived", 
    "_HeadquartersPlugin__onRemoveCommandReceived", 
    "_HeadquartersPlugin__setInFocusForPlayer", 
    "_HeadquartersPlugin__startHQBattle", 
    "_HeadquartersPlugin__visibleHQ", 
    "_getMarkerFromTargetID", 
    "_markers", 
    "_onNearestObjectiveChanged", 
    "_onPlayerMissionReset", 
    "_onPlayerMissionUpdated", 
    "_onVehicleFeedbackReceived", 
    "_updateHighlight", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "resetHQHighlight", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__activateDestructibleMarker

- Kind: method
- Signature: (self, entityId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__doAttentionToHQ

- Kind: method
- Signature: (self, senderID, hqId, duration, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "hqId", 
      "duration", 
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__getMarkerMatrix

- Kind: method
- Signature: (self, destructibleEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "destructibleEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__getVehicleDamageType

- Kind: method
- Signature: (self, attackerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "setSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityAdded

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, entityId, newHealth, maxHealth, attackerID, attackReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "entityId", 
      "newHealth", 
      "maxHealth", 
      "attackerID", 
      "attackReason", 
      "hitFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityRemoved

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityStateChanged

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onHQInFocus

- Kind: method
- Signature: (self, hqEntityID, entityInFocusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hqEntityID", 
      "entityInFocusData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, oneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "oldTargetID", 
      "oldTargetType", 
      "newTargetID", 
      "newTargetType", 
      "oneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__startHQBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onNearestObjectiveChanged

- Kind: method
- Signature: (self, objID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onPlayerMissionReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mission", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._updateHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.resetHQHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.INVALID_COMMAND_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.INVALID_MARKER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCtrlScope", 
    "updatePositions"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.LOG_ERROR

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__addCanvas

- Kind: method
- Signature: (self, sessionProvider, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sessionProvider", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__createPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__destroyPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__markerWasHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHovered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__removeCanvas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__setMarkerDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__setPlugin

- Kind: method
- Signature: (self, pluginName, startPlugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pluginName", 
      "startPlugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._isMarkerHoveringEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.canvas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "symbol", 
      "matrixProvider", 
      "active", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "CommonMarkerType.NORMAL"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.isIBCEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.isStickyEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.markerIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHovered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setActiveCameraAimOffset

- Kind: method
- Signature: (self, aimOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setColorBlindFlag

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isColorBlind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setColorsSchemes

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "defaultSchemes", 
      "colorBlindSchemes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setIsPivotAtCameraForMarkers

- Kind: method
- Signature: (self, isPivotAtCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPivotAtCamera"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerBoundCheckEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minYOffset", 
      "maxYOffset", 
      "distanceForMinYOffset", 
      "maxBoost", 
      "boostStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerMinScale

- Kind: method
- Signature: (self, markerID, minScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, inFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "inFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale", 
      "bounds", 
      "innerBounds", 
      "cullDistance", 
      "markerBoundsScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerSettings", 
      "notify"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setScaleProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "minScale", 
      "maxScale", 
      "defScale", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "40", 
      "100", 
      "100", 
      "3.0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setShowExInfoFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.updateCameraAimOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.PROGRESS_CIRCLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ReplyStateForMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_AUTO_COMMIT_STATE_TO_STATE", 
    "_SectorBasesPlugin__basesToBeActive", 
    "_SectorBasesPlugin__capturedBases", 
    "_SectorBasesPlugin__checkPlayerInsideCircle", 
    "_SectorBasesPlugin__clazz", 
    "_SectorBasesPlugin__getMarkerIDForBaseID", 
    "_SectorBasesPlugin__highlightedBaseID", 
    "_SectorBasesPlugin__insideCircle", 
    "_SectorBasesPlugin__makeMarkerSticky", 
    "_SectorBasesPlugin__onActionAddedToMarkerReceived", 
    "_SectorBasesPlugin__onRemoveCommandReceived", 
    "_SectorBasesPlugin__onSectorBaseActiveStateChanged", 
    "_SectorBasesPlugin__onSectorBaseAdded", 
    "_SectorBasesPlugin__onSectorBaseCaptured", 
    "_SectorBasesPlugin__onSectorBasePointsUpdate", 
    "_SectorBasesPlugin__onVehicleEntered", 
    "_SectorBasesPlugin__onVehicleLeft", 
    "_SectorBasesPlugin__resetBaseHighlight", 
    "_SectorBasesPlugin__setInFocusForPlayer", 
    "_getMarkerFromTargetID", 
    "_markers", 
    "_onPlayerMissionReset", 
    "_onPlayerMissionUpdated", 
    "_updateHighlight", 
    "fini", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "init", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__checkPlayerInsideCircle

- Kind: method
- Signature: (self, baseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__getMarkerIDForBaseID

- Kind: method
- Signature: (self, baseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__makeMarkerSticky

- Kind: method
- Signature: (self, targetID, setSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "setSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onActionAddedToMarkerReceived

- Kind: method
- Signature: (self, senderID, commandID, markerType, uniqueBaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "commandID", 
      "markerType", 
      "uniqueBaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseActiveStateChanged

- Kind: method
- Signature: (self, baseId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseAdded

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectorBase", 
      "isInBase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam", 
      "points", 
      "capturingStopped", 
      "invadersCount", 
      "expectedCaptureTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onVehicleEntered

- Kind: method
- Signature: (self, type_, idx, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type_", 
      "idx", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onVehicleLeft

- Kind: method
- Signature: (self, type_, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type_", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__resetBaseHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__setInFocusForPlayer

- Kind: method
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, oneShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "oldTargetID", 
      "oldTargetType", 
      "newTargetID", 
      "newTargetType", 
      "oneShot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._onPlayerMissionReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mission", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._updateHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getMarkerType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getTargetIDFromMarkerID

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MARKER_Y_OFFSET", 
    "WARNING_ID_TO_MARKER_TYPE", 
    "WarningMarker", 
    "X_DIR", 
    "Y_DIR", 
    "Z_DIR", 
    "_SectorWarningPlugin__generateMatrix", 
    "_SectorWarningPlugin__onShowSectorWarning", 
    "_SectorWarningPlugin__onTransitionTimerUpdated", 
    "_SectorWarningPlugin__updateTimer", 
    "init", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__generateMatrix

- Kind: method
- Signature: (self, direction, edgeStart, edgeEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "direction", 
      "edgeStart", 
      "edgeEnd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__onShowSectorWarning

- Kind: method
- Signature: (self, edgeID, warningID, targetSectorGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "edgeID", 
      "warningID", 
      "targetSectorGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__onTransitionTimerUpdated

- Kind: method
- Signature: (self, sectorGroupID, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectorGroupID", 
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__updateTimer

- Kind: method
- Signature: (self, marker, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SectorWaypointsPlugin__currentEndTime", 
    "_SectorWaypointsPlugin__currentWaypointPositon", 
    "_SectorWaypointsPlugin__currentWaypointSector", 
    "_SectorWaypointsPlugin__marker", 
    "_SectorWaypointsPlugin__markerActiveState", 
    "_SectorWaypointsPlugin__markers", 
    "_SectorWaypointsPlugin__onGameNotificationRecieved", 
    "_SectorWaypointsPlugin__onSectorBaseCaptured", 
    "_SectorWaypointsPlugin__onTransitionTimerUpdated", 
    "_SectorWaypointsPlugin__onWaypointsForPlayerActivated", 
    "_SectorWaypointsPlugin__shownWaypoints", 
    "_SectorWaypointsPlugin__suspendedForBase", 
    "_SectorWaypointsPlugin__suspendedForLane", 
    "_SectorWaypointsPlugin__timeCB", 
    "fini", 
    "init", 
    "start", 
    "stop", 
    "updatePositions"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onGameNotificationRecieved

- Kind: method
- Signature: (self, notificationType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notificationType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onTransitionTimerUpdated

- Kind: method
- Signature: (self, sectorGroupID, seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectorGroupID", 
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waypointSectorTimeTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_StepRepairPointPlugin__markers", 
    "_StepRepairPointPlugin__onCircleStatusChanged", 
    "_StepRepairPointPlugin__onStepRepairPointActiveStateChanged", 
    "_StepRepairPointPlugin__onStepRepairPointAdded", 
    "_StepRepairPointPlugin__onTimerUpdated", 
    "_StepRepairPointPlugin__onVehicleEntered", 
    "_StepRepairPointPlugin__onVehicleLeft", 
    "fini", 
    "init", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onCircleStatusChanged

- Kind: method
- Signature: (self, type_, pointId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type_", 
      "pointId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onStepRepairPointActiveStateChanged

- Kind: method
- Signature: (self, pointId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pointId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onStepRepairPointAdded

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onTimerUpdated

- Kind: method
- Signature: (self, type_, pointId, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type_", 
      "pointId", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onVehicleEntered

- Kind: method
- Signature: (self, type_, idx, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type_", 
      "idx", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onVehicleLeft

- Kind: method
- Signature: (self, type_, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type_", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_markers2d.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.VEHICLE_HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WARNING_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOMBING", 
    "NONE", 
    "PROTECTED", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "max", 
    "min", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.min

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "offset", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP.offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ALLY_OWNER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ENEMY_OWNER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._EPIC_BASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._MAX_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._MEDIUM_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._NEAR_MARKER_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._SMALL_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.viewvalues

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

- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getActiveCommandID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getBoundCheckEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.getOwningTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setActiveCommandID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setBoundCheckEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker.setOwningTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.BaseMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._checkNextState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._getMarkerFromTargetID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setActiveState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerReplied (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerRepliesAndCheckState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent._setMarkerReplyCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ChatCommunicationComponent — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.DefaultMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EPIC_NOTIFICATION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._asdict (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._make (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData._replace (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData.entityTypeInFocus (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData.isInFocus (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.EntityInFocusData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager._FrontlineMarkersManager__onRespawnScreenVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager.stopPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._getAnyMarkerRepliedByPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onSpectatorModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._onVehicleDeployed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin._updateHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineRespawnableVehicleMarkerPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__activateDestructibleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__doAttentionToHQ (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__getMarkerMatrix (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__getVehicleDamageType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__makeMarkerSticky (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onDestructibleEntityStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onHQInFocus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__setInFocusForPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._HeadquartersPlugin__startHQBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._getMarkerFromTargetID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin._updateHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getMarkerSubtype (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getMarkerType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.resetHQHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.HeadquartersPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController.getCtrlScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController.updatePositions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.IVehiclesAndPositionsController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType.getEnumValueByName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._createCanvas (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.createExternalComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.createMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.destroyMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.getPlugin (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.invokeMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setColorsSchemes (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setMarkerSticky (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setScaleProps (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.startPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.stopPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.canvas (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.isIBCEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.isStickyEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager.markerIds (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — INHERITS → gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.MarkersManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyToAxis (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyToOrigin (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyV4Point (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.applyVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.get (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.getElement (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.invert (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.invertOrthonormal (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.lookAt (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.orthogonalProjection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.perspectiveProjection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.postMultiply (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.preMultiply (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.set (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setElement (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setIdentity (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateX (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateY (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateYPR (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setRotateZ (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setTranslate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.setZero (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.determinant (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.isMirrored (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.pitch (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.roll (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.scale (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.translation (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix.yaw (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.PROGRESS_CIRCLE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.ReplyStateForMarker — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__checkPlayerInsideCircle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__getMarkerIDForBaseID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__makeMarkerSticky (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseActiveStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onSectorBasePointsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onVehicleEntered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__onVehicleLeft (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__resetBaseHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._SectorBasesPlugin__setInFocusForPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._getMarkerFromTargetID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin._updateHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getMarkerSubtype (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getMarkerType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.FrontlineMissionsPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorBasesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__generateMatrix (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__onShowSectorWarning (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__onTransitionTimerUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin._SectorWarningPlugin__updateTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWarningPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onGameNotificationRecieved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onTransitionTimerUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin._SectorWaypointsPlugin__onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin.updatePositions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.SectorWaypointsPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onCircleStatusChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onStepRepairPointActiveStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onStepRepairPointAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onTimerUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onVehicleEntered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin._StepRepairPointPlugin__onVehicleLeft (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.StepRepairPointPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.VEHICLE_HIT_FLAGS — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.angle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.cross2D (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.distSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.distTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.dot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.flatDistSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.flatDistTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.getVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.isFinite (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.list (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.normalise (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.scale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.set (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.setPitchYaw (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.setVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.signedAngle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.tuple (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.isReference (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.length (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.lengthSquared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.x (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2.y (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.angle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.cross2D (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.distSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.distTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.dot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.flatDistSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.flatDistTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.getVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isFinite (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isZero (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.list (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.normalise (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.scale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.set (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.setPitchYaw (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.setVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.signedAngle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.tuple (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.isReference (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.length (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.lengthSquared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.pitch (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.x (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.y (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.yaw (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3.z (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.cross2D (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.distSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.distTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.dot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.flatDistSqrTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.flatDistTo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.getVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.isFinite (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.list (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.normalise (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.scale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.set (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.setPitchYaw (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.setVector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.tuple (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.isReference (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.length (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.lengthSquared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.w (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.x (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.y (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4.z (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WARNING_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.max (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.min (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP.source (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGClampMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP.offset (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP.source (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d.WGTerrainMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.getActionName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isBattleChatAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.isUnitChatAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d._EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_markers2d — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:48Z | runtime_introspection | Read-only REPL inventory: 357 symbols and 355 relationships.
