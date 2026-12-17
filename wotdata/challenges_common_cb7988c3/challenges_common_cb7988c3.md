# challenges_common runtime API

- Module: challenges_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:22Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### challenges_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CHALLENGES_FAIL_QUEST_POSTFIX", 
    "CHALLENGES_PDATA_KEY", 
    "CHALLENGES_QUEST_PREFIX", 
    "CHALLENGE_MIN_VEHICLE_LEVEL", 
    "CHALLENGE_TOKEN_TYPE_TO_PREFIX", 
    "ChallengeConfig", 
    "ChallengeDifficulties", 
    "ChallengeMainRewardTypes", 
    "ChallengeTokenPrefixes", 
    "ChallengeTokenType", 
    "ChallengeTypes", 
    "ChallengesConfig", 
    "Enum", 
    "TYPE_CHECKING", 
    "_Enum", 
    "absolute_import", 
    "isChallengeFailQuest", 
    "isChallengeQuest", 
    "isChallengeToken", 
    "makeChallengeFailQuestID", 
    "makeChallengeTokenID", 
    "time", 
    "unique", 
    "viewitems"
  ]
}

### challenges_common.CHALLENGES_FAIL_QUEST_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### challenges_common.CHALLENGES_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### challenges_common.CHALLENGES_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### challenges_common.CHALLENGE_MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### challenges_common.CHALLENGE_TOKEN_TYPE_TO_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### challenges_common.ChallengeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "allowedCompletions", 
    "attempts", 
    "challengeID", 
    "challengeType", 
    "difficulty", 
    "finishTime", 
    "freeRestartsPerCompletion", 
    "getTokenID", 
    "isAvailable", 
    "isEnabled", 
    "mainRewardType", 
    "priority", 
    "quests", 
    "restartPrice", 
    "startTime", 
    "tokenIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengeConfig.allowedCompletions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.attempts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.challengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.challengeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.difficulty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.freeRestartsPerCompletion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.getTokenID

- Kind: method
- Signature: (self, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common.ChallengeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.ChallengeConfig.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common.ChallengeConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.ChallengeConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.mainRewardType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.restartPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeConfig.tokenIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

### challenges_common.ChallengeDifficulties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### challenges_common.ChallengeMainRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### challenges_common.ChallengeTokenPrefixes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "ATTEMPT", 
    "BASE", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengeTokenType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "ATTEMPT", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengeTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "REGULAR", 
    "SPECIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### challenges_common.ChallengesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "challengesConfigs", 
    "challengesIDs", 
    "enabledChallengesIDs", 
    "getChallengeConfig", 
    "isEnabled", 
    "specialChallengesIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengesConfig.challengesConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

### challenges_common.ChallengesConfig.challengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

### challenges_common.ChallengesConfig.enabledChallengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

### challenges_common.ChallengesConfig.getChallengeConfig

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common.ChallengesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.ChallengesConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

### challenges_common.ChallengesConfig.specialChallengesIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

### challenges_common.Enum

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

### challenges_common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common.Enum", 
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

### challenges_common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### challenges_common._Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue", 
    "makeValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### challenges_common._Enum.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common._Enum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common._Enum.makeValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "challenges_common._Enum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.isChallengeFailQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.isChallengeQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.isChallengeToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.makeChallengeFailQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.makeChallengeTokenID

- Kind: function
- Signature: (tokenType, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tokenType", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/challenges_common.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### challenges_common.unique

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

### challenges_common.viewitems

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

- challenges_common.ChallengeConfig — DECLARES_METHOD → challenges_common.ChallengeConfig.getTokenID (Runtime class dictionary)
- challenges_common.ChallengeConfig — DECLARES_METHOD → challenges_common.ChallengeConfig.isAvailable (Runtime class dictionary)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.allowedCompletions (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.attempts (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.challengeID (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.challengeType (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.difficulty (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.finishTime (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.freeRestartsPerCompletion (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.isEnabled (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.mainRewardType (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.priority (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.quests (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.restartPrice (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.startTime (Runtime property descriptor)
- challenges_common.ChallengeConfig — DECLARES_PROPERTY → challenges_common.ChallengeConfig.tokenIDs (Runtime property descriptor)
- challenges_common.ChallengeConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeDifficulties — INHERITS → challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengeMainRewardTypes — INHERITS → challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengeTokenPrefixes — INHERITS → __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeTokenType — INHERITS → __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeTypes — INHERITS → challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengesConfig — DECLARES_METHOD → challenges_common.ChallengesConfig.getChallengeConfig (Runtime class dictionary)
- challenges_common.ChallengesConfig — DECLARES_PROPERTY → challenges_common.ChallengesConfig.challengesConfigs (Runtime property descriptor)
- challenges_common.ChallengesConfig — DECLARES_PROPERTY → challenges_common.ChallengesConfig.challengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig — DECLARES_PROPERTY → challenges_common.ChallengesConfig.enabledChallengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig — DECLARES_PROPERTY → challenges_common.ChallengesConfig.isEnabled (Runtime property descriptor)
- challenges_common.ChallengesConfig — DECLARES_PROPERTY → challenges_common.ChallengesConfig.specialChallengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- challenges_common.Enum — DECLARES_METHOD → challenges_common.Enum._convert (Runtime class dictionary)
- challenges_common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- challenges_common._Enum — DECLARES_METHOD → challenges_common._Enum.hasValue (Runtime class dictionary)
- challenges_common._Enum — DECLARES_METHOD → challenges_common._Enum.makeValue (Runtime class dictionary)
- challenges_common._Enum — INHERITS → enum.Enum (Runtime class __bases__)
- challenges_common — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:22Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 35 relationships.
