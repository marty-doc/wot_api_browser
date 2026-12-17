# uilogging.player_satisfaction_rating.logging_constants runtime API

- Module: uilogging.player_satisfaction_rating.logging_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:02Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### uilogging.player_satisfaction_rating.logging_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD_TO_KEY", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "DENUNCIATIONS", 
    "Enum", 
    "FEATURE", 
    "MIN_VIEW_TIME", 
    "NO_MIN_VIEW_TIME", 
    "POST_BATTLE_CM_ACTION_TO_PLAYER_SATISFACTION_CM_ACTION", 
    "PlayerSatisfactionRatingCMActions", 
    "PlayerSatisfactionRatingInfoKeys", 
    "PlayerSatisfactionRatingKeys", 
    "PlayerSatisfactionRatingLogActions", 
    "PlayerSatisfactionRatingRadialMenuActions", 
    "PlayerSatisfationRatingInviteSource", 
    "RADIAL_MENU_ACTIONS_TO_LOGGING_ACTIONS", 
    "USER", 
    "absolute_import"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.BATTLE_CHAT_COMMAND_NAMES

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

### uilogging.player_satisfaction_rating.logging_constants.DENUNCIATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "APPEAL", 
    "BOT", 
    "ENEMY_ORDER", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY", 
    "ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.Enum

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

### uilogging.player_satisfaction_rating.logging_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.Enum", 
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

### uilogging.player_satisfaction_rating.logging_constants.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.player_satisfaction_rating.logging_constants.MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.player_satisfaction_rating.logging_constants.NO_MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BLACKLIST", 
    "COMMENDATION", 
    "COMPLAIN", 
    "CREATE_PLATOON", 
    "CREATE_UNIT", 
    "FRIEND_ACTION", 
    "NO_ACTION", 
    "SEND_MESSAGE", 
    "UNTRACKED_ACTION", 
    "VOICE_MESSAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingInfoKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARENA_ID_KEY", 
    "BATTLE_PHASE_KEY", 
    "IS_ALIVE_KEY", 
    "PHASE_TIME_KEY", 
    "PREBATTLE_ID_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_GUI", 
    "COMMAND_WHEEL", 
    "CONTEXT_MENU", 
    "CREATE_PLATOON", 
    "HOT_KEY", 
    "RESPONSE", 
    "TEAM_SCORE_TAB", 
    "TEAM_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "OPENED", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HELP_ASKED", 
    "HELP_PROVIDE", 
    "NO_ACTION", 
    "RETREAT", 
    "THANK_YOU", 
    "UNTRACKED_ACTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfationRatingInviteSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FULL_STATS_VIEW", 
    "IN_BATTLE_GUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.player_satisfaction_rating.logging_constants.USER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.player_satisfaction_rating.logging_constants.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.DENUNCIATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.Enum — DECLARES_METHOD → uilogging.player_satisfaction_rating.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingInfoKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfationRatingInviteSource — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.USER — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:02Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 11 relationships.
