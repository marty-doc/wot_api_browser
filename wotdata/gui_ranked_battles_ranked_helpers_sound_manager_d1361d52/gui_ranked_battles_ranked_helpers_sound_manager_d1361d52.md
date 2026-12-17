# gui.ranked_battles.ranked_helpers.sound_manager runtime API

- Module: gui.ranked_battles.ranked_helpers.sound_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:23Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_helpers.sound_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AmbientType", 
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "RANKEDBATTLES_ALIASES", 
    "RANKED_MAIN_PAGE_SOUND_SPACE", 
    "RANKED_OVERLAY_SOUND_SPACE", 
    "RANKED_SUBVIEW_SOUND_SPACE", 
    "RankedSoundManager", 
    "Sounds", 
    "WWISE", 
    "_DIVISION_TO_PROGRESSION_SOUND", 
    "_TYPE_TO_AMBIENT"
  ]
}

### gui.ranked_battles.ranked_helpers.sound_manager.AmbientType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HANGAR", 
    "NATURE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER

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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings", 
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

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.RANKEDBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 206, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_helpers.sound_manager.RANKED_MAIN_PAGE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.RANKED_OVERLAY_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.RANKED_SUBVIEW_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RankedSoundManager__isFirstEntrance", 
    "clear", 
    "onSoundModeChanged", 
    "setAmbient", 
    "setCustomProgressSound", 
    "setDefaultProgressSound", 
    "setOverlayStateOff", 
    "setOverlayStateOn", 
    "setProgressSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.onSoundModeChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isRankedSoundMode", 
      "initialProgressionState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setAmbient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ambientType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setCustomProgressSound

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setDefaultProgressSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setOverlayStateOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setOverlayStateOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setProgressSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "divisionUserID", 
      "isLoud"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/sound_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_helpers.sound_manager.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "DESELECT_EVENT", 
    "FIRST_SELECT_EVENT", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_STATE", 
    "MAIN_PAGE_AMBIENT_OFF_EVENT", 
    "MAIN_PAGE_AMBIENT_ON_EVENT", 
    "MAIN_PAGE_AMBIENT_STATE", 
    "MAIN_PAGE_AMBIENT_STATE_1", 
    "MAIN_PAGE_AMBIENT_STATE_2", 
    "MAIN_PAGE_SPACE_NAME", 
    "MAIN_PAGE_STATE", 
    "MAIN_PAGE_STATE_OFF", 
    "MAIN_PAGE_STATE_ON", 
    "OVERLAY_HANGAR_FILTERED", 
    "OVERLAY_HANGAR_FILTERED_OFF", 
    "OVERLAY_HANGAR_FILTERED_ON", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SPACE_NAME", 
    "PROGRESSION_STATE", 
    "PROGRESSION_STATE_1_DIVISION", 
    "PROGRESSION_STATE_2_DIVISION", 
    "PROGRESSION_STATE_3_DIVISION", 
    "PROGRESSION_STATE_DEFAULT", 
    "PROGRESSION_STATE_LEAGUES", 
    "PROGRESSION_STATE_QUALIFICATION", 
    "PROGRESSION_STATE_SHOP", 
    "SELECT_EVENT", 
    "SUBVIEW_HANGAR_FILTERED", 
    "SUBVIEW_HANGAR_FILTERED_OFF", 
    "SUBVIEW_HANGAR_FILTERED_ON", 
    "SUBVIEW_HANGAR_GENERAL", 
    "SUBVIEW_HANGAR_GENERAL_OFF", 
    "SUBVIEW_HANGAR_GENERAL_ON", 
    "SUBVIEW_SPACE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.ranked_battles.ranked_helpers.sound_manager.AmbientType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — DECLARES_PROPERTY → gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.sound_manager.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.onSoundModeChanged (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setAmbient (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setCustomProgressSound (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setDefaultProgressSound (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setOverlayStateOff (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setOverlayStateOn (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — DECLARES_METHOD → gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager.setProgressSound (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.sound_manager.RankedSoundManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.sound_manager — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.sound_manager — IMPORTS → WWISE (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:23Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.
