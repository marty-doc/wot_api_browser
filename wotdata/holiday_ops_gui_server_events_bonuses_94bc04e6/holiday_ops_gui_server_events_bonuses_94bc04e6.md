# holiday_ops.gui.server_events.bonuses runtime API

- Module: holiday_ops.gui.server_events.bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:05Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### holiday_ops.gui.server_events.bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BattleTokensBonus", 
    "CelebrityActionTokensBonus", 
    "CelebrityQuestTokenParts", 
    "CurrenciesBonus", 
    "GuestQuestTokenActionType", 
    "GuestsQuestsTokens", 
    "HOCoinTokenBonus", 
    "HOCurrenciesBonus", 
    "HOCurrency", 
    "HORandomResourceBonus", 
    "HOToyBonus", 
    "HO_RANDOM_RESOURCE", 
    "HO_TOOLTIPS", 
    "IItemsCache", 
    "R", 
    "SimpleBonus", 
    "TEXT_FORMATTERS", 
    "TokensBonus", 
    "_isHORandomResourceBonus", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getCoinToken", 
    "groupsBonusFactory", 
    "hoCurrenciesFactory", 
    "hoTokensFactory", 
    "makeHtmlString", 
    "parseCelebrityTokenActionType", 
    "text_styles", 
    "tokensFactory", 
    "typing"
  ]
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "actionType", 
    "format", 
    "formattedList", 
    "getGuestName", 
    "getName", 
    "isAnim", 
    "isDecoration", 
    "isShowInGUI", 
    "isStory", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.actionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.getGuestName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isDecoration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isStory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts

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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "formattedList", 
    "getCode", 
    "getIconBySize", 
    "getIconLabel", 
    "getList", 
    "getTooltip", 
    "getWrappedEpicBonusList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.CurrenciesBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.CurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.GuestQuestTokenActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "ANIM", 
    "DECORATION", 
    "STORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "guestName", 
      "actionType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getIconBySize", 
    "getTooltipData", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.bonuses.BattleTokensBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getIconLabel", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.server_events.bonuses.CurrenciesBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOCurrency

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

### holiday_ops.gui.server_events.bonuses.HORandomResourceBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_format", 
    "_getFormattedMessage", 
    "getTooltipData", 
    "parseValue"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.HORandomResourceBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HORandomResourceBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HORandomResourceBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HORandomResourceBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HORandomResourceBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HORandomResourceBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HORandomResourceBonus.parseValue

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HORandomResourceBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HOToyBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getIsNew", 
    "isSplittable"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.HOToyBonus.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.HOToyBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.HO_RANDOM_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.bonuses.HO_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "HO_COIN_TOKEN", 
    "HO_COMMON_SET", 
    "HO_RANDOM_RESOURCE", 
    "HO_RESOURCE", 
    "HO_RESOURCE_FOR_SHOP", 
    "HO_RESOURCE_LIST", 
    "HO_REWARD_KIT_RESTRICTION", 
    "HO_SACK_RANDOM_REWARD", 
    "HO_TANKMAN_NOT_RECRUITED", 
    "SHORT_COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "TANKMAN_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.bonuses.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache"
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache"
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.server_events.bonuses.IItemsCache"
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "center", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.SimpleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.gui.server_events.bonuses.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses._isHORandomResourceBonus

- Kind: function
- Signature: (bonusValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.getCoinToken

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/gift_machine_helper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.groupsBonusFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.hoCurrenciesFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.hoTokensFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/bonuses.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.server_events.bonuses.parseCelebrityTokenActionType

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.bonuses.tokensFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1491, 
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

- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.BattleTokensBonus._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.BattleTokensBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.actionType (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.format (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.getGuestName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.getName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isAnim (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isDecoration (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus.isStory (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityActionTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getCode (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.CurrenciesBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.CurrenciesBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.GuestQuestTokenActionType — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus.getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOCoinTokenBonus — INHERITS → gui.server_events.bonuses.BattleTokensBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOCurrenciesBonus — INHERITS → gui.server_events.bonuses.CurrenciesBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HORandomResourceBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HORandomResourceBonus._format (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HORandomResourceBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HORandomResourceBonus._getFormattedMessage (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HORandomResourceBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HORandomResourceBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HORandomResourceBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HORandomResourceBonus.parseValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HORandomResourceBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HOToyBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.HOToyBonus.getIsNew (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.HOToyBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.HO_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.server_events.bonuses.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.server_events.bonuses.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.server_events.bonuses.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.server_events.bonuses.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.server_events.bonuses.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus._format (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.carouselFormat (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.format (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getCompensationReason (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getContext (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getIconResource (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getName (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.isCompensation (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.isEqual (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.setValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.updateContext (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.TokensBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.TokensBonus.getCount (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.TokensBonus.getTokens (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.TokensBonus — DECLARES_METHOD → holiday_ops.gui.server_events.bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.server_events.bonuses.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.bonuses — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.server_events.bonuses — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- holiday_ops.gui.server_events.bonuses — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.server_events.bonuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:05Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 114 relationships.
