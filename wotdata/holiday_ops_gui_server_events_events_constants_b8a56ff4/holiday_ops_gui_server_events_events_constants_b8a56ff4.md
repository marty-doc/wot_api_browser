# holiday_ops.gui.server_events.events_constants runtime API

- Module: holiday_ops.gui.server_events.events_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:08Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### holiday_ops.gui.server_events.events_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CELEBRITY_MARATHON_MASTERY_PREFIX", 
    "CELEBRITY_MARATHON_PREFIX", 
    "CELEBRITY_QUESTS_PREFIX", 
    "CelebrityQuestTokenParts", 
    "HO_PIGGY_BANK_MARATHON_PREFIX", 
    "absolute_import"
  ]
}

### holiday_ops.gui.server_events.events_constants.CELEBRITY_MARATHON_MASTERY_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.events_constants.CELEBRITY_MARATHON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.events_constants.CELEBRITY_QUESTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "partsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "typeNum", 
      "questNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "fullQuestID", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "dayNum", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.events_constants.HO_PIGGY_BANK_MARATHON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.events_constants.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:08Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 19 relationships.
