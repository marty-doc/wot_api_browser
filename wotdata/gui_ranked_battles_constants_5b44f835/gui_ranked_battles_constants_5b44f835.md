# gui.ranked_battles.constants runtime API

- Module: gui.ranked_battles.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:16Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.ranked_battles.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARCHIVE_SEASON_ID", 
    "AWARDS_ORDER", 
    "AlertTypes", 
    "CONST_CONTAINER", 
    "Currency", 
    "DEFAULT_REWARDS_COUNT", 
    "ENTITLEMENT_EVENT_TOKEN", 
    "Enum", 
    "FINAL_LEADER_QUEST", 
    "FINAL_QUEST_PATTERN", 
    "LOBBY_SUB_LANDING_PARAM", 
    "MAX_GROUPS_IN_DIVISION", 
    "NOT_IN_LEAGUES_QUEST", 
    "QUALIFICATION_QUEST", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_QUEST_ID_PREFIX", 
    "RankTypes", 
    "RankedDossierKeys", 
    "RankedTokenQuestPostfix", 
    "SEASON_RATING_PARAM", 
    "STANDARD_POINTS_COUNT", 
    "SeasonGapStates", 
    "SeasonResultTokenPatterns", 
    "YEAR_AWARDS_BONUS_ORDER", 
    "YEAR_AWARDS_ORDER", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX", 
    "YEAR_POINTS_TOKEN", 
    "YEAR_STRIPE_CLIENT_TOKEN", 
    "YEAR_STRIPE_SERVER_TOKEN", 
    "YearAwardsNames", 
    "ZERO_DIVISION_ID", 
    "ZERO_RANK_ID", 
    "unique"
  ]
}

### gui.ranked_battles.constants.ARCHIVE_SEASON_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.AlertTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PRIME", 
    "SEASON", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.ranked_battles.constants.CONST_CONTAINER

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

### gui.ranked_battles.constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.CONST_CONTAINER", 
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

### gui.ranked_battles.constants.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.ranked_battles.constants.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.constants.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.constants.DEFAULT_REWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.ENTITLEMENT_EVENT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.Enum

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

### gui.ranked_battles.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.constants.Enum", 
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

### gui.ranked_battles.constants.FINAL_LEADER_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.FINAL_QUEST_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.LOBBY_SUB_LANDING_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.MAX_GROUPS_IN_DIVISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.NOT_IN_LEAGUES_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.QUALIFICATION_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ranked_battles.constants.RANKED_QUEST_ID_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.RankTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACCOUNT", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.RankedTokenQuestPostfix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "FINAL", 
    "LEADER", 
    "SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.SEASON_RATING_PARAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.STANDARD_POINTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.SeasonGapStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BANNED_IN_DIVISIONS", 
    "BANNED_IN_LEAGUES", 
    "BANNED_NOT_IN_DIVISIONS", 
    "BANNED_NOT_IN_SEASON", 
    "IN_DIVISIONS", 
    "IN_LEAGUES", 
    "NOT_IN_DIVISIONS", 
    "NOT_IN_SEASON", 
    "ROLLED_IN_DIVISIONS", 
    "ROLLED_IN_LEAGUES", 
    "ROLLED_NOT_IN_DIVISIONS", 
    "ROLLED_NOT_IN_SEASON", 
    "WAITING_IN_DIVISIONS", 
    "WAITING_IN_LEAGUES", 
    "WAITING_NOT_IN_DIVISIONS", 
    "WAITING_NOT_IN_SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.SeasonResultTokenPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.YEAR_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.YEAR_STRIPE_CLIENT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.YEAR_STRIPE_SERVER_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.constants.YearAwardsNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIG", 
    "LARGE", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.ranked_battles.constants.ZERO_DIVISION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.ZERO_RANK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.constants.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.ranked_battles.constants.AlertTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — DECLARES_METHOD → gui.ranked_battles.constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.ranked_battles.constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.constants.Currency — DECLARES_METHOD → gui.ranked_battles.constants.Currency.convertExternal (Runtime class dictionary)
- gui.ranked_battles.constants.Currency — DECLARES_METHOD → gui.ranked_battles.constants.Currency.currencyExternalName (Runtime class dictionary)
- gui.ranked_battles.constants.Currency — DECLARES_METHOD → gui.ranked_battles.constants.Currency.currencyInternalName (Runtime class dictionary)
- gui.ranked_battles.constants.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.Enum — DECLARES_METHOD → gui.ranked_battles.constants.Enum._convert (Runtime class dictionary)
- gui.ranked_battles.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.constants.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.constants.RankTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.RankedTokenQuestPostfix — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.SeasonGapStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.SeasonResultTokenPatterns — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.constants.YearAwardsNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:16Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 21 relationships.
