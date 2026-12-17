# holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:42Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EconomicBonusHelper", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "HoEconomicBonusModel", 
    "HoEconomicBonusTooltipModel", 
    "NyEconomicBonusTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "getBonusTokensDependencies", 
    "toPrettyCumulativeBonusValue", 
    "toPrettySingleBonusValue", 
    "viewitems"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Kind: method
- Signature: (cls, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "counts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Kind: method
- Signature: (cls, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "counter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken

- Kind: method
- Signature: (cls, tokenID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getMaxBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getGuestsActionQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guestName", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getTokensRewardCount

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestNameByQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestsActionTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guestName", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "quest", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestIndex

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestPrice

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsWithRewards

- Kind: method
- Signature: (cls, tokenIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getStoryGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.isQuestAvailable

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens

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

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_economic_bonus_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getIsMaxBonus", 
    "getTotalQuestsQuantity", 
    "setEconomicBonuses", 
    "setIsMaxBonus", 
    "setTotalQuestsQuantity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getIsMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getTotalQuestsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setEconomicBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setIsMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setTotalQuestsQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NyEconomicBonusTooltip__updateEconomicBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_economic_bonus_tooltip.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_economic_bonus_tooltip.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.getBonusTokensDependencies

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
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.toPrettyCumulativeBonusValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.toPrettySingleBonusValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/bonuses.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.viewitems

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

- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getIsMaxBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setIsMaxBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:42Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 73 relationships.
