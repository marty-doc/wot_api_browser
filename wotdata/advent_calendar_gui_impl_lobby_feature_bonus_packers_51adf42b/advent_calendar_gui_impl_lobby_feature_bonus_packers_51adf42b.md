# advent_calendar.gui.impl.lobby.feature.bonus_packers runtime API

- Module: advent_calendar.gui.impl.lobby.feature.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:52Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BaseCrewSkinBonusUIPacker", 
    "BaseCustomizationBonusUIPacker", 
    "BaseTmanTemplateBonusPacker", 
    "BaseTokenBonusUIPacker", 
    "BonusUIPacker", 
    "C11nProgressTokenBonus", 
    "CrewSkinBonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IconBonusModel", 
    "LootBoxPacker", 
    "LootboxTokensPacker", 
    "ProgressionCustomizationBonusUIPacker", 
    "R", 
    "RewardItemModel", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateBonusPacker", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getDefaultBonusPackersMap", 
    "getRecruitInfo", 
    "getRewardBonusMapping", 
    "getRewardBonusPacker", 
    "typing"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collectionItemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "crewSkin", 
      "count", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "recruitInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "complexToken"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus", 
      "_", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "complexToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "crewSkin", 
      "count", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsCache", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_adventController", 
    "_getContentId", 
    "_pack", 
    "getCustomToolTip", 
    "packTooltipPayload"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.getCustomToolTip

- Kind: method
- Signature: (cls, bonus, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.packTooltipPayload

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_c11nService", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getType", 
    "setIcon", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/reward_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/token_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TokenBonusUIPacker__packBattleBonusX5Token", 
    "_getBonusModel", 
    "_getTokenBonusPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData", 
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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.first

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRewardBonusMapping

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRewardBonusPacker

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
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.py", 
    "first_line": 55, 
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

- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.buyItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.createCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPaints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyles (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.sellItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.packTooltipPayload (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker — INHERITS → advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.bonus_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:52Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 194 relationships.
