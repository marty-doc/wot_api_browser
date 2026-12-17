# holiday_ops_common.ho_constants runtime API

- Module: holiday_ops_common.ho_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:10Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### holiday_ops_common.ho_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "ALL_HO_TOYS_COLLECTIONS", 
    "BATTLE_PROGRESS_CATEGORY", 
    "CEIL_EPSILON", 
    "COLLECTION_SLOTS_XML_PATH", 
    "CURRENCY_RECORDS", 
    "CURRENT_EVENT_NAME", 
    "CURRENT_YEAR_BADGE_ID", 
    "CelebrityBattleQuestTypes", 
    "CelebrityQuestTokenParts", 
    "ConstInjector", 
    "CurrentHOConstants", 
    "CustomizationObjects", 
    "DEFAULT_OBJECT_UNLOCK_LEVEL", 
    "DEFAULT_XP_BONUS_CHOICE", 
    "EVENT_STATE", 
    "EntrypointState", 
    "FRIEND_CUSTOMIZATION_OBJECTS_MAP", 
    "FriendCustomizationObjects", 
    "GUEST_QUEST_DEFAULT_INDEX", 
    "HOATMReward", 
    "HOCurrency", 
    "HOFriendServiceDataTokens", 
    "HO_BRANCH_MAX_LEVEL", 
    "HO_BRANCH_MIN_LEVEL", 
    "HO_CURRENCY_IDX_TO_NAME", 
    "HO_CURRENCY_NAME_TO_IDX", 
    "HO_LOGS", 
    "HO_QUEST_GROUP_ID", 
    "HO_TOY_TEMPLATE", 
    "INVALID_TOY_ID", 
    "INV_TOYS_DEFAULT_VALUE", 
    "LEVEL_REWARD_ID_TEMPLATE", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_TOKEN", 
    "MAX_ATMOSPHERE_LVL", 
    "MAX_COLLECTION_LEVEL", 
    "MEGA_TOY_TYPES", 
    "MIN_ATMOSPHERE_LVL", 
    "MIN_TANK_SLOTS_LVL", 
    "OBJECT_MAX_LEVEL", 
    "OBJECT_MIN_LEVEL", 
    "PET_TOKEN", 
    "PET_TOKEN_LIFETIME", 
    "PREVIOUS_YEARS_BADGE_IDS", 
    "RANDOM_TYPE", 
    "RANDOM_VALUE", 
    "RewardKitSettings", 
    "SACK_CATEGORY_TO_LEVEL", 
    "SACK_LEVEL_TO_CATEGORY", 
    "SACK_OWNER_CUSTOMIZATION_SLOT_GROUP", 
    "SACK_OWNER_TOY_TYPES", 
    "SackLootBox", 
    "SoftException", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOY_OBJECTS_IDS_BY_NAME", 
    "TOY_SEEN_MASK", 
    "TOY_TYPES", 
    "TOY_TYPES_BY_FRIEND_OBJECT", 
    "TOY_TYPES_BY_OBJECT", 
    "TOY_TYPES_BY_OBJECT_WITH_RANDOM", 
    "TOY_TYPES_WITH_RANDOM", 
    "TOY_TYPE_IDS_BY_NAME", 
    "TOY_USUAL_TYPES", 
    "ToyDropSources", 
    "ToyTypes", 
    "VARIADIC_DISCOUNTS_XML_PATH", 
    "YEARS", 
    "YEARS_INFO", 
    "_CURRENT_YEAR", 
    "_FIRST_ARCHIVE_YEAR", 
    "_LAST_ARCHIVE_YEAR", 
    "_makeATMRewardFullName", 
    "_makeATMRewardUnlockToken", 
    "absolute_import", 
    "basestring", 
    "constants", 
    "enum", 
    "getObjectByType", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HO_CHALLENGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops_common.ho_constants.CEIL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### holiday_ops_common.ho_constants.COLLECTION_SLOTS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.CURRENCY_RECORDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREDITS", 
    "CREDITS_FACTOR", 
    "FREE_XP", 
    "FREE_XP_FACTOR", 
    "XP", 
    "XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.CURRENT_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.CURRENT_YEAR_BADGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.CelebrityBattleQuestTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DILIGENCE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts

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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts", 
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

### holiday_ops_common.ho_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.CustomizationObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.DEFAULT_OBJECT_UNLOCK_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.DEFAULT_XP_BONUS_CHOICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.EVENT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "ENABLED", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.EntrypointState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "OPEN", 
    "POST_BATTLES", 
    "PRE_BATTLES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops_common.ho_constants.FriendCustomizationObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.GUEST_QUEST_DEFAULT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.HOATMReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.HOFriendServiceDataTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "ALL_DECORATIONS", 
    "CELEBRITY_QUEST_COMPLETED", 
    "GUEST_ANIMS", 
    "GUEST_A_DECORATIONS", 
    "GUEST_A_QUEST_ANIM_1", 
    "GUEST_A_QUEST_ANIM_2", 
    "GUEST_A_QUEST_ANIM_3", 
    "GUEST_A_QUEST_COMPLETED", 
    "GUEST_A_QUEST_DECORATION_1", 
    "GUEST_A_QUEST_DECORATION_2", 
    "GUEST_A_QUEST_DECORATION_3", 
    "GUEST_A_QUEST_DECORATION_4", 
    "GUEST_A_QUEST_DECORATION_5", 
    "GUEST_A_QUEST_STORY_1", 
    "GUEST_QUESTS", 
    "HANGAR_DECORATIONS", 
    "HANGAR_DECORATION_FAIR", 
    "HANGAR_DECORATION_FIR", 
    "HANGAR_DECORATION_INSTALLATION", 
    "HO_PIGGY_BANK_RESOURCE_COLLECTING", 
    "SACK_OWNER_UNLOCK", 
    "UNLOCKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.HO_BRANCH_MAX_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.HO_BRANCH_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.HO_LOGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "makeLogValueForXPBonusChoiceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.HO_LOGS.makeLogValueForXPBonusChoiceID

- Kind: method
- Signature: (cls, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.HO_LOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.HO_QUEST_GROUP_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.HO_TOY_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.INVALID_TOY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.LEVEL_REWARD_ID_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_REWARD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.MAX_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MAX_COLLECTION_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MIN_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MIN_TANK_SLOTS_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.OBJECT_MAX_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.OBJECT_MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.PET_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.PET_TOKEN_LIFETIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.RANDOM_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.RANDOM_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.RewardKitSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHRISTMAS", 
    "FAIRYTALE", 
    "NEW_YEAR", 
    "ORIENTAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.SackLootBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "LEVEL_1", 
    "LEVEL_2", 
    "LEVEL_3", 
    "LEVEL_4", 
    "LEVEL_5", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### holiday_ops_common.ho_constants.TOKEN_VARIADIC_DISCOUNT_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.TOY_SEEN_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "COLLECTION", 
    "INVENTORY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ToyDropSources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADVENT_CALENDAR", 
    "ALL", 
    "BIG_BOXES", 
    "CUSTOMIZATION_OBJECTS", 
    "GUEST", 
    "SACK_OWNER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ToyTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.VARIADIC_DISCOUNTS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.YEARS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE", 
    "YEAR27", 
    "getFullYearNumFromYearStr", 
    "getYearNumFromYearStr", 
    "getYearStrFromYearNum"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.YEARS.getFullYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS.getYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS.getYearStrFromYearNum

- Kind: method
- Signature: (yearNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants._CURRENT_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants._FIRST_ARCHIVE_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants._LAST_ARCHIVE_YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants._makeATMRewardFullName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants._makeATMRewardUnlockToken

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.getObjectByType

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_constants.viewitems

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

- holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops_common.ho_constants.CURRENCY_RECORDS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CelebrityBattleQuestTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_constants.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops_common.ho_constants.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops_common.ho_constants.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_constants.ConstInjector.inject (Runtime class dictionary)
- holiday_ops_common.ho_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CustomizationObjects — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.EVENT_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.EntrypointState — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops_common.ho_constants.FriendCustomizationObjects — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOATMReward — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOFriendServiceDataTokens — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HO_LOGS — DECLARES_METHOD → holiday_ops_common.ho_constants.HO_LOGS.makeLogValueForXPBonusChoiceID (Runtime class dictionary)
- holiday_ops_common.ho_constants.HO_LOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.RewardKitSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.SackLootBox — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- holiday_ops_common.ho_constants.TOY_SEEN_MASK — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.ToyDropSources — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.ToyTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS — DECLARES_METHOD → holiday_ops_common.ho_constants.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants — IMPORTS → constants (Runtime module namespace reference)
- holiday_ops_common.ho_constants — IMPORTS → enum (Runtime module namespace reference)
- holiday_ops_common.ho_constants — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:10Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 61 relationships.
