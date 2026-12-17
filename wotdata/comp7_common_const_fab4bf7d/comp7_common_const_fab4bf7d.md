# comp7_common_const runtime API

- Module: comp7_common_const
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:22Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### comp7_common_const

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BattleStatuses", 
    "COMP7_ENTITLEMENT_EXPIRES", 
    "COMP7_MASKOT_ID", 
    "COMP7_OFFER_GIFT_TEMPLATE", 
    "COMP7_OFFER_PREFIX", 
    "COMP7_OFFER_REWARD_CATEGORY_TOKEN_TEMPLATE", 
    "COMP7_OFFER_WEEKLY_QUESTS_REWARD_GIFT_TOKEN_TEMPLATE", 
    "COMP7_OFFER_WEEKLY_QUESTS_REWARD_TOKEN_TEMPLATE", 
    "COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX", 
    "COMP7_WEEKLY_QUESTS_COMPLETE_TOKEN_REGEXP", 
    "COMP7_YEARLY_ACHIEVEMENT_PREFIX", 
    "COMP7_YEARLY_REWARD_TOKEN", 
    "Comp7EntitlementCodes", 
    "Comp7QualificationState", 
    "Comp7QuestType", 
    "SEASONS_IN_YEAR", 
    "SEASON_POINTS_ASSETS", 
    "SEASON_POINTS_ENTITLEMENTS", 
    "absolute_import", 
    "activityPointsEntNameBySeasonNumber", 
    "eliteRankEntNameBySeasonNumber", 
    "enum", 
    "isComp7YearlyAchievement", 
    "maxRankEntNameBySeasonNumber", 
    "n", 
    "offerRewardCategoryToken", 
    "offerRewardGiftToken", 
    "offerWeeklyQuestsRewardTokenPrefixBySeasonNumber", 
    "parseRatingEnt", 
    "qualificationQuestIDBySeasonNumber", 
    "qualificationTokenBySeasonNumber", 
    "ratingEntNameBySeasonNumber", 
    "re", 
    "rentVehiclesQuestIDBySeasonNumber", 
    "seasonNameBySeasonNumber", 
    "seasonPointsAssetBySeasonNumber", 
    "seasonPointsCodeBySeasonNumber", 
    "tokenPrefixBySeasonNumber", 
    "typing", 
    "weeklyQuestsCompleteTokenName"
  ]
}

### comp7_common_const.BattleStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DESERTER", 
    "FINISHED_RANGE", 
    "FINISHED_WITH_ERROR", 
    "LOSE", 
    "STARTED", 
    "STARTED_RANGE", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_common_const.COMP7_ENTITLEMENT_EXPIRES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### comp7_common_const.COMP7_MASKOT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_GIFT_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_REWARD_CATEGORY_TOKEN_TEMPLATE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_WEEKLY_QUESTS_REWARD_GIFT_TOKEN_TEMPLATE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_WEEKLY_QUESTS_REWARD_TOKEN_TEMPLATE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_WEEKLY_QUESTS_COMPLETE_TOKEN_REGEXP

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "_sre.SRE_Pattern"
}

### comp7_common_const.COMP7_YEARLY_ACHIEVEMENT_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common_const.COMP7_YEARLY_REWARD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_common_const.Comp7EntitlementCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVITY_POINTS", 
    "ALL", 
    "LEGEND_RANK", 
    "RATING_POINTS", 
    "SEASON_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_common_const.Comp7QualificationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMPLETED", 
    "FINALIZING", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "WAITING_BATTLE_RESULTS", 
    "isBattleAllowed", 
    "isCalculationQualificationRating", 
    "isQualificationActive", 
    "isResultsProcessing", 
    "isUnitAllowed", 
    "states"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_common_const.Comp7QualificationState.isBattleAllowed

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QualificationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.Comp7QualificationState.isCalculationQualificationRating

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QualificationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.Comp7QualificationState.isQualificationActive

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QualificationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.Comp7QualificationState.isResultsProcessing

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QualificationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.Comp7QualificationState.isUnitAllowed

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QualificationState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_common_const.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common_const.Comp7QuestType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.SEASONS_IN_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_common_const.activityPointsEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.eliteRankEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.isComp7YearlyAchievement

- Kind: function
- Signature: (achievementName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievementName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.maxRankEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.n

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_common_const.offerRewardCategoryToken

- Kind: function
- Signature: (token, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "token", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.offerRewardGiftToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.offerWeeklyQuestsRewardTokenPrefixBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.parseRatingEnt

- Kind: function
- Signature: (entCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.qualificationQuestIDBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.qualificationTokenBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.ratingEntNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.rentVehiclesQuestIDBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.seasonNameBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.seasonPointsAssetBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.seasonPointsCodeBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.tokenPrefixBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_common_const.weeklyQuestsCompleteTokenName

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/common/comp7_common_const.py", 
    "first_line": 96, 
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

- comp7_common_const.BattleStatuses — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_common_const.Comp7EntitlementCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_common_const.Comp7QualificationState — DECLARES_METHOD → comp7_common_const.Comp7QualificationState.isBattleAllowed (Runtime class dictionary)
- comp7_common_const.Comp7QualificationState — DECLARES_METHOD → comp7_common_const.Comp7QualificationState.isCalculationQualificationRating (Runtime class dictionary)
- comp7_common_const.Comp7QualificationState — DECLARES_METHOD → comp7_common_const.Comp7QualificationState.isQualificationActive (Runtime class dictionary)
- comp7_common_const.Comp7QualificationState — DECLARES_METHOD → comp7_common_const.Comp7QualificationState.isResultsProcessing (Runtime class dictionary)
- comp7_common_const.Comp7QualificationState — DECLARES_METHOD → comp7_common_const.Comp7QualificationState.isUnitAllowed (Runtime class dictionary)
- comp7_common_const.Comp7QualificationState — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_common_const.Comp7QuestType — DECLARES_METHOD → comp7_common_const.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7_common_const.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_common_const — IMPORTS → enum (Runtime module namespace reference)
- comp7_common_const — IMPORTS → re (Runtime module namespace reference)
- comp7_common_const — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:22Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 13 relationships.
