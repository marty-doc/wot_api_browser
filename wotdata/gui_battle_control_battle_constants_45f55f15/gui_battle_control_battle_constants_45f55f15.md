# gui.battle_control.battle_constants runtime API

- Module: gui.battle_control.battle_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:55Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ALL_VEHICLE_GUI_ITEMS", 
    "AUTO_ROTATION_FLAG", 
    "AttributeEnumItem", 
    "BATTLE_CTRL_ID", 
    "BATTLE_CTRL_NAMES", 
    "BonusRibbonLabel", 
    "CACHE_RECORDS_IDS", 
    "CANT_SHOOT_ERROR", 
    "CANT_SHOOT_PRIORITIES", 
    "CONST_CONTAINER", 
    "COUNTDOWN_STATE", 
    "CROSSHAIR_VIEW_ID", 
    "DEVICE_STATES_RANGE", 
    "DEVICE_STATE_AS_DAMAGE", 
    "DEVICE_STATE_CRITICAL", 
    "DEVICE_STATE_DESTROYED", 
    "DEVICE_STATE_NORMAL", 
    "DeathZoneTimerViewState", 
    "DestroyTimerViewState", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EXTRA_PREFIX_LENGTH", 
    "EXTRA_SUFFIX", 
    "Enum", 
    "Enumeration", 
    "FEEDBACK_EVENT_ID", 
    "GAS_ATTACK_STATE", 
    "HIT_FLAGS", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "MARKER_DEFAULT_HIT_STATES", 
    "MARKER_EMPTY_HIT_STATE", 
    "MARKER_FREQUENT_HIT_STATE", 
    "MARKER_FREQUENT_HIT_STATES", 
    "MARKER_HIT_EVENTS", 
    "MULTIPLE_TEAMS_TYPE", 
    "NET_TYPE_OVERRIDE", 
    "NEUTRAL_TEAM", 
    "PERSONAL_EFFICIENCY_TYPE", 
    "PLAYERS_PANEL_LENGTH", 
    "PLAYER_GUI_PROPS", 
    "PREDICTION_INDICATOR_MAX_ON_SCREEN", 
    "PROGRESS_CIRCLE_TYPE", 
    "R", 
    "REPAIR_STATE_ID", 
    "REUSABLE_BATTLE_CTRL_IDS", 
    "SECTOR_STATE", 
    "SECTOR_STATE_ID", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "STRATEGIC_CAMERA_ID", 
    "TIMER_VIEW_STATE", 
    "TRACK_WITHIN_TRACK_DEVICES", 
    "TabsAliases", 
    "VEHICLE_COMPLEX_ITEMS", 
    "VEHICLE_DEVICES", 
    "VEHICLE_DEVICE_IN_COMPLEX_ITEM", 
    "VEHICLE_GUI_ITEMS", 
    "VEHICLE_INDICATOR_TYPE", 
    "VEHICLE_LOCATION", 
    "VEHICLE_UPDATE_INTERVAL", 
    "VEHICLE_VIEW_STATE", 
    "VEHICLE_VIEW_STATE_ID_TO_WEATHER_ZONE_NAME", 
    "VEHICLE_WAINING_INTERVAL", 
    "VIEW_COMPONENT_RULE", 
    "WHEELED_VEHICLE_DEVICES", 
    "WinStatus", 
    "absolute_import", 
    "getBattleCtrlName", 
    "makeExtraName", 
    "range", 
    "viewitems"
  ]
}

### gui.battle_control.battle_constants.AUTO_ROTATION_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IGNORE_IN_UI", 
    "TURN_OFF", 
    "TURN_ON"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.battle_control.battle_constants.AttributeEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

### gui.battle_control.battle_constants.AttributeEnumItem.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.AttributeEnumItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "defval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.BATTLE_CTRL_ID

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

### gui.battle_control.battle_constants.BonusRibbonLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BASE_BONUS_LABEL", 
    "NO_BONUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_constants.CACHE_RECORDS_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INITIAL_MODULES", 
    "RELATIONS", 
    "TMP_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_constants.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.DEVICE_STATE_CRITICAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_constants.DEVICE_STATE_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_constants.DEVICE_STATE_NORMAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entered", 
    "finishTime", 
    "isCausingDamage", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "totalTime", 
    "zoneID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState.makeCloseTimerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "zoneID", 
      "isCausingDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DeathZoneTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DestroyTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "code", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.DestroyTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DestroyTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DestroyTimerViewState.makeCloseTimerState

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DestroyTimerViewState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DestroyTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DestroyTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DestroyTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DestroyTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.DestroyTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.DestroyTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.ENTITY_IN_FOCUS_TYPE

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

### gui.battle_control.battle_constants.EXTRA_PREFIX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.EXTRA_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.FEEDBACK_EVENT_ID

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

### gui.battle_control.battle_constants.GAS_ATTACK_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEAD", 
    "INSIDE_CLOUD", 
    "INSIDE_SAFE_ZONE", 
    "NEAR_CLOUD", 
    "NEAR_SAFE", 
    "NO_ATTACK", 
    "PREPEARING", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HP_DAMAGE", 
    "IS_ALLAY", 
    "IS_BATTLE_CONSUMABLES", 
    "IS_BLOCKED", 
    "IS_CRITICAL", 
    "IS_HIGH_EXPLOSIVE", 
    "IS_NON_PLAYER_ATTACK_REASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_constants.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.MULTIPLE_TEAMS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FFA", 
    "MIXED", 
    "TDM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.NET_TYPE_OVERRIDE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "DISABLED", 
    "PILLBOX_MODE", 
    "SIEGE_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_constants.NEUTRAL_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.PERSONAL_EFFICIENCY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.battle_constants.PLAYERS_PANEL_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.PREDICTION_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.PROGRESS_CIRCLE_TYPE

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

### gui.battle_control.battle_constants.REPAIR_STATE_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COOLDOWN", 
    "DISABLED", 
    "READY", 
    "REPAIRING", 
    "UNRESOLVED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### gui.battle_control.battle_constants.SHELL_QUANTITY_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_constants.SHELL_SET_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.STRATEGIC_CAMERA_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AERIAL", 
    "TRAJECTORY", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.TabsAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOOSTERS", 
    "QUESTS_PROGRESS", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.battle_constants.VEHICLE_INDICATOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AT_SPG", 
    "DEFAULT", 
    "SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.VEHICLE_LOCATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.VEHICLE_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.battle_constants.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.VEHICLE_WAINING_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.battle_constants.VIEW_COMPONENT_RULE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_constants.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "winnerTeam", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.getBattleCtrlName

- Kind: function
- Signature: (ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.makeExtraName

- Kind: function
- Signature: (entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entityName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.battle_control.battle_constants.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_constants.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_constants.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_constants.range"
}

### gui.battle_control.battle_constants.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_constants.range"
}

### gui.battle_control.battle_constants.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_constants.range"
}

### gui.battle_control.battle_constants.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.battle_constants.AUTO_ROTATION_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.battle_control.battle_constants.AttributeEnumItem — DECLARES_METHOD → gui.battle_control.battle_constants.AttributeEnumItem.get (Runtime class dictionary)
- gui.battle_control.battle_constants.AttributeEnumItem — INHERITS → enumerations.EnumItem (Runtime class __bases__)
- gui.battle_control.battle_constants.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.BonusRibbonLabel — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_constants.CACHE_RECORDS_IDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_constants.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.battle_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.battle_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DeathZoneTimerViewState.makeCloseAllState (Runtime class dictionary)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DeathZoneTimerViewState.makeCloseTimerState (Runtime class dictionary)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DeathZoneTimerViewState.needToCloseAll (Runtime class dictionary)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DeathZoneTimerViewState.needToCloseTimer (Runtime class dictionary)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DeathZoneTimerViewState.needToShow (Runtime class dictionary)
- gui.battle_control.battle_constants.DeathZoneTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DestroyTimerViewState.makeCloseAllState (Runtime class dictionary)
- gui.battle_control.battle_constants.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DestroyTimerViewState.makeCloseTimerState (Runtime class dictionary)
- gui.battle_control.battle_constants.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DestroyTimerViewState.needToCloseAll (Runtime class dictionary)
- gui.battle_control.battle_constants.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DestroyTimerViewState.needToCloseTimer (Runtime class dictionary)
- gui.battle_control.battle_constants.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.battle_constants.DestroyTimerViewState.needToShow (Runtime class dictionary)
- gui.battle_control.battle_constants.DestroyTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration.all (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration.inject (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration.keys (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration.lookup (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — DECLARES_METHOD → gui.battle_control.battle_constants.Enumeration.of (Runtime class dictionary)
- gui.battle_control.battle_constants.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.Enum — DECLARES_METHOD → gui.battle_control.battle_constants.Enum._convert (Runtime class dictionary)
- gui.battle_control.battle_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.GAS_ATTACK_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.HIT_FLAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_constants.MULTIPLE_TEAMS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.NET_TYPE_OVERRIDE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_constants.PERSONAL_EFFICIENCY_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.battle_constants.PROGRESS_CIRCLE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.REPAIR_STATE_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.STRATEGIC_CAMERA_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.TabsAliases — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.battle_constants.VEHICLE_INDICATOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.VEHICLE_LOCATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.VIEW_COMPONENT_RULE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.empty (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.isLose (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.isValid (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — DECLARES_METHOD → gui.battle_control.battle_constants.WinStatus.isWin (Runtime class dictionary)
- gui.battle_control.battle_constants.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_constants.range — DECLARES_METHOD → gui.battle_control.battle_constants.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.battle_constants.range — DECLARES_METHOD → gui.battle_control.battle_constants.range.count (Runtime class dictionary)
- gui.battle_control.battle_constants.range — DECLARES_METHOD → gui.battle_control.battle_constants.range.index (Runtime class dictionary)
- gui.battle_control.battle_constants.range — DECLARES_PROPERTY → gui.battle_control.battle_constants.range.start (Runtime property descriptor)
- gui.battle_control.battle_constants.range — DECLARES_PROPERTY → gui.battle_control.battle_constants.range.step (Runtime property descriptor)
- gui.battle_control.battle_constants.range — DECLARES_PROPERTY → gui.battle_control.battle_constants.range.stop (Runtime property descriptor)
- gui.battle_control.battle_constants.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:55Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 70 relationships.
