# gui.ranked_battles.ranked_builders.widget_vos runtime API

- Module: gui.ranked_battles.ranked_builders.widget_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:21Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_builders.widget_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "AcquiredStepsStatesCollector", 
    "CONST_CONTAINER", 
    "CustomStepsStatesCollector", 
    "LeagueAddVOs", 
    "LostStepsStatesCollector", 
    "QualAddVOs", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "Rank", 
    "StateBlock", 
    "StepsStatesCollector", 
    "WidgetPreferences", 
    "_BLOCKS_VOS_BUILDERS", 
    "_BONUS_STEPS", 
    "_DECREASE_SEQUENCE_NEW_STEPS", 
    "_DECREASE_SEQUENCE_STEPS", 
    "_INCREASE_SEQUENCE_NEW_STEPS", 
    "_INCREASE_SEQUENCE_STEPS", 
    "_NEUTRAL_SEQUENCE_STEPS", 
    "_SequencePart", 
    "_buildDecreaseRankVO", 
    "_buildDivisionRecieveVO", 
    "_buildIncreaseRankVO", 
    "_buildInitRankVO", 
    "_buildLeagueRecieveVO", 
    "_buildLeagueUpdateVO", 
    "_buildQualificationIdleVO", 
    "_buildQualificationRecieveVO", 
    "_buildSameRankVO", 
    "_getBlockVO", 
    "_getBonusBattleState", 
    "_getBonusStepsLabel", 
    "_getDivisionVO", 
    "_getFinalState", 
    "_getInfoTexts", 
    "_getLeagueVO", 
    "_getQualificationVO", 
    "_getRankVO", 
    "_getStepsVO", 
    "_logger", 
    "_updateShield", 
    "_updateSteps", 
    "backport", 
    "getBonusMultiplierLabel", 
    "getLeagueAdditionalVOs", 
    "getQualAddVOs", 
    "getVOsSequence", 
    "logging", 
    "namedtuple", 
    "shared_vos", 
    "text_styles", 
    "typing"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSpecializedState"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector._getSpecializedState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER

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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER", 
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

### gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getSpecializedState", 
    "_resultState"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector._getSpecializedState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LeagueAddVOs(currentEfficiencyVO, currentRatingVO, lastEfficiencyVO, lastRatingVO)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentEfficiencyVO", 
    "currentRatingVO", 
    "lastEfficiencyVO", 
    "lastRatingVO"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LeagueAddVOs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LeagueAddVOs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.currentEfficiencyVO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.currentRatingVO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.lastEfficiencyVO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.lastRatingVO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSpecializedState"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector._getSpecializedState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

QualAddVOs(currentBattles, totalBattles)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentBattles", 
    "totalBattles"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new QualAddVOs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new QualAddVOs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs", 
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

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs.currentBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs.totalBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs"
}

### gui.ranked_battles.ranked_builders.widget_vos.RANKEDBATTLES_ALIASES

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

### gui.ranked_battles.ranked_builders.widget_vos.Rank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ICON_SIZES", 
    "getAchievedStepsCount", 
    "getDivision", 
    "getDivisionUserName", 
    "getID", 
    "getIcon", 
    "getProgress", 
    "getQuest", 
    "getQuests", 
    "getShieldStatus", 
    "getState", 
    "getStepsCountToAchieve", 
    "getType", 
    "getUserName", 
    "isAcquired", 
    "isCurrent", 
    "isFinal", 
    "isFirstInDivision", 
    "isInitial", 
    "isInitialForNextDivision", 
    "isLastInDivision", 
    "isLost", 
    "isNewForPlayer", 
    "isQualification", 
    "isRewardClaimed", 
    "isUnburnable", 
    "isVisualUnburnable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getAchievedStepsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getDivisionUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getShieldStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getStepsCountToAchieve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isAcquired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isFirstInDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isInitialForNextDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isLastInDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isLost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isNewForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isQualification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isRewardClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isUnburnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.Rank.isVisualUnburnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.Rank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_models.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StateBlock(state, lastID, currentID, additionalVOs)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "additionalVOs", 
    "currentID", 
    "lastID", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock", 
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

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StateBlock object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock", 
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

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StateBlock object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock", 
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

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock.additionalVOs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock"
}

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock.currentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock"
}

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock.lastID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock"
}

### gui.ranked_battles.ranked_builders.widget_vos.StateBlock.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StateBlock"
}

### gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_StepsStatesCollector__getBaseState", 
    "_getSpecializedState", 
    "getStates"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector._StepsStatesCollector__getBaseState

- Kind: method
- Signature: (rank, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rank", 
      "step"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector._getSpecializedState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector.getStates

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WidgetPreferences(isAnimationEnabled, isHuge, hasAdditionalRankInfo)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hasAdditionalRankInfo", 
    "isAnimationEnabled", 
    "isHuge"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences", 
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

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WidgetPreferences object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences", 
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

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WidgetPreferences object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences", 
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

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.hasAdditionalRankInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences"
}

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.isAnimationEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences"
}

### gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.isHuge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences"
}

### gui.ranked_battles.ranked_builders.widget_vos._SequencePart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHAIN_HEAD", 
    "CHAIN_MIDDLE", 
    "CHAIN_TAIL", 
    "NOT_IN_CHAIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.ranked_builders.widget_vos._buildDecreaseRankVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildDivisionRecieveVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildIncreaseRankVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildInitRankVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildLeagueRecieveVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildLeagueUpdateVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildQualificationIdleVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildQualificationRecieveVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._buildSameRankVO

- Kind: function
- Signature: (preferences, stateBlock, sequenceState, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "preferences", 
      "stateBlock", 
      "sequenceState", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getBlockVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "preferences", 
      "state", 
      "infoText", 
      "nextInfoText", 
      "rankLeftVO", 
      "rankRightVO", 
      "newRankVO", 
      "steps", 
      "newSteps", 
      "leagueVO", 
      "newLeagueVO", 
      "divisionVO", 
      "finalState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getBonusBattleState

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getBonusStepsLabel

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
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getDivisionVO

- Kind: function
- Signature: (divisionID, newDivisionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "divisionID", 
      "newDivisionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getFinalState

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "preferences", 
      "state", 
      "rankLeftVO", 
      "rankRightVO", 
      "steps"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getInfoTexts

- Kind: function
- Signature: (stateBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stateBlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getLeagueVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "leagueID", 
      "efficiencyVO", 
      "positionVO", 
      "title", 
      "infoText"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getQualificationVO

- Kind: function
- Signature: (rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rank"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getRankVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rank", 
      "preferences", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._getStepsVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rank", 
      "preferences", 
      "statesCollector"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector>"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._logger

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

### gui.ranked_battles.ranked_builders.widget_vos._updateShield

- Kind: function
- Signature: (rankVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rankVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos._updateSteps

- Kind: function
- Signature: (stepsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stepsVO"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.getBonusMultiplierLabel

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
    "filename": "scripts/client/gui/ranked_battles/ranked_helpers/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.getLeagueAdditionalVOs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "currentEfficiency", 
      "currentEfficiencyDiff", 
      "currentRating", 
      "lastEfficiency", 
      "lastEfficiencyDiff", 
      "lastRating"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.getQualAddVOs

- Kind: function
- Signature: (battlesInQualification, totalQualificationBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battlesInQualification", 
      "totalQualificationBattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.getVOsSequence

- Kind: function
- Signature: (preferences, stateBlocks, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "preferences", 
      "stateBlocks", 
      "ranks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/widget_vos.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.widget_vos.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector._getSpecializedState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.AcquiredStepsStatesCollector — INHERITS → gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector._getSpecializedState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector — INHERITS → gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._make (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.currentEfficiencyVO (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.currentRatingVO (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.lastEfficiencyVO (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs.lastRatingVO (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.LeagueAddVOs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector._getSpecializedState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.LostStepsStatesCollector — INHERITS → gui.ranked_battles.ranked_builders.widget_vos.CustomStepsStatesCollector (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._make (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs.currentBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs.totalBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.QualAddVOs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getAchievedStepsCount (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getDivisionUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getID (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getIcon (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getProgress (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getQuest (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getShieldStatus (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getStepsCountToAchieve (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getType (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isAcquired (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isCurrent (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isFinal (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isFirstInDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isInitial (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isInitialForNextDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isLastInDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isLost (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isNewForPlayer (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isQualification (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isRewardClaimed (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isUnburnable (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.Rank.isVisualUnburnable (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.Rank — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StateBlock._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StateBlock._make (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StateBlock._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.StateBlock.additionalVOs (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.StateBlock.currentID (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.StateBlock.lastID (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.StateBlock.state (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.StateBlock — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector._StepsStatesCollector__getBaseState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector._getSpecializedState (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector.getStates (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.StepsStatesCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._make (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_METHOD → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.hasAdditionalRankInfo (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.isAnimationEnabled (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — DECLARES_PROPERTY → gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences.isHuge (Runtime property descriptor)
- gui.ranked_battles.ranked_builders.widget_vos.WidgetPreferences — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos._SequencePart — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_builders.widget_vos — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_builders.widget_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.widget_vos — IMPORTS → gui.ranked_battles.ranked_builders.shared_vos (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.widget_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.widget_vos — IMPORTS → logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.widget_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:21Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 81 relationships.
