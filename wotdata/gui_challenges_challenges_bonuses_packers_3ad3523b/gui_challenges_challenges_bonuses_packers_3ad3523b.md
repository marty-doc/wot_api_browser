# gui.challenges.challenges_bonuses_packers runtime API

- Module: gui.challenges.challenges_bonuses_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:36Z
- Symbols: 385
- Resources: 0

## Runtime symbols

### gui.challenges.challenges_bonuses_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AttachmentsSetTokenBonus", 
    "AttachmentsSetTokenBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusModel", 
    "BonusUIPacker", 
    "CREW_BONUS_X3_TOKEN", 
    "ChallengeMainRewardTypes", 
    "ChallengesAttachmentsSetTokenBonusPacker", 
    "ChallengesBPCoinBonusUIPacker", 
    "ChallengesBlueprintBonusUIPacker", 
    "ChallengesCrewBookBonusUIPacker", 
    "ChallengesCrewSkinBonusUIPacker", 
    "ChallengesCurrenciesBonusUIPacker", 
    "ChallengesCurrencyBonusUIPacker", 
    "ChallengesCustomizationsBonusUIPacker", 
    "ChallengesGoodiesBonusUIPacker", 
    "ChallengesItemBonusUIPacker", 
    "ChallengesLootBoxBonusUIPacker", 
    "ChallengesPostBattleLootBoxBonusUIPacker", 
    "ChallengesPostBattlePremiumBonusUIPacker", 
    "ChallengesPostBattleTmanTemplateBonusUIPacker", 
    "ChallengesPremiumBonusUIPacker", 
    "ChallengesSlotsBonusUIPacker", 
    "ChallengesTmanTemplateBonusUIPacker", 
    "ChallengesTokenBonusUIPacker", 
    "ChallengesVehiclesBonusUIPacker", 
    "CrewBookBonusUIPacker", 
    "CrewSkinBonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "CurrencyBP", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoodiesBonusUIPacker", 
    "ICustomizationService", 
    "ItemBonusUIPacker", 
    "Money", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleBonusUIPacker", 
    "SkillModel", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VEH_COMP_R_ID", 
    "VehicleType", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BONUSES", 
    "_getVehicleUIData", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "copy", 
    "dependency", 
    "first", 
    "getChallengesBonusPacker", 
    "getChallengesPostBattleBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getLocalizedBonusName", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "getUnicName", 
    "int2roman", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

### gui.challenges.challenges_bonuses_packers.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NAME", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ATTACHMENTS_SET_NAME_RES", 
    "_ATTACHMENTS_SET_TOOLTIP_RES", 
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.challenges.challenges_bonuses_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.challenges.challenges_bonuses_packers.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "getBonusType", 
    "getCount", 
    "getDescription", 
    "getId", 
    "getIsElite", 
    "getIsInHangar", 
    "getIsRent", 
    "getLevel", 
    "getOverlayType", 
    "getSkills", 
    "getSkillsType", 
    "getStyleID", 
    "getType", 
    "getVehicleShortName", 
    "setBonusType", 
    "setCount", 
    "setDescription", 
    "setId", 
    "setIsElite", 
    "setIsInHangar", 
    "setIsRent", 
    "setLevel", 
    "setOverlayType", 
    "setSkills", 
    "setStyleID", 
    "setType", 
    "setVehicleShortName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.challenges.challenges_bonuses_packers.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getIsRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setBonusType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsInHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setIsRent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setSkills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setStyleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/bonus_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.BonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.BonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes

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

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_pack", 
    "getTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker.getTooltip

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker", 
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
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChallengesCustomizationsBonusUIPacker__getCompensation", 
    "_ChallengesCustomizationsBonusUIPacker__isLockedStyle", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__getCompensation

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__isLockedStyle

- Kind: method
- Signature: (cls, bonus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packIconBonusModel", 
    "_packSingleBoosterBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "bonus", 
      "icon", 
      "count", 
      "label", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "booster", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ChallengesItemBonusUIPacker__getDescription", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._ChallengesItemBonusUIPacker__getDescription

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker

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
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChallengesTmanTemplateBonusUIPacker__getBonusImageName", 
    "_ChallengesTmanTemplateBonusUIPacker__packTmanSkills", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "recruitInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__packTmanSkills

- Kind: method
- Signature: (cls, skillsArrayModel, recruit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "skillsArrayModel", 
      "recruit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ChallengesTokenBonusUIPacker__packBattleBonusX5Token", 
    "_ChallengesTokenBonusUIPacker__packCrewBonusX3Token", 
    "_getTokenBonusPackers", 
    "_getTooltipsPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packCrewBonusX3Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengesVehiclesBonusUIPacker__customizationService", 
    "_ChallengesVehiclesBonusUIPacker__fillVehicleInfo", 
    "_ChallengesVehiclesBonusUIPacker__getCompensation", 
    "_getContentId", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__fillVehicleInfo

- Kind: method
- Signature: (cls, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__getCompensation

- Kind: method
- Signature: (cls, bonus, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, compensationBonus, vehicle, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "compensationBonus", 
      "vehicle", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker", 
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
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker", 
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
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Currency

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

### gui.challenges.challenges_bonuses_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Currency", 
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

### gui.challenges.challenges_bonuses_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Currency", 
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

### gui.challenges.challenges_bonuses_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Currency", 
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

### gui.challenges.challenges_bonuses_packers.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker", 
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
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext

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

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext", 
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

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext", 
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

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext", 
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

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext"
}

### gui.challenges.challenges_bonuses_packers.GUI_ITEM_TYPE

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

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packIconBonusModel", 
    "_packMentorLicensesBonus", 
    "_packRecertificationFormsBonus", 
    "_packSingleBoosterBonus", 
    "_packSingleDemountKitBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "icon", 
      "count", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "form", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "booster", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "demountkit", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ICustomizationService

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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService"
}

### gui.challenges.challenges_bonuses_packers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ICustomizationService", 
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

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.challenges.challenges_bonuses_packers.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.challenges.challenges_bonuses_packers.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money"
}

### gui.challenges.challenges_bonuses_packers.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### gui.challenges.challenges_bonuses_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.SkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsZero", 
    "getName", 
    "setIsZero", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.challenges.challenges_bonuses_packers.SkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/skill_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.SkillModel.getIsZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/skill_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.SkillModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/skill_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.SkillModel.setIsZero

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/skill_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.SkillModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/skill_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.TOOLTIPS_CONSTANTS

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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel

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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusModel", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker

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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker", 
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

### gui.challenges.challenges_bonuses_packers.TooltipData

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

### gui.challenges.challenges_bonuses_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData", 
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

### gui.challenges.challenges_bonuses_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData", 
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

### gui.challenges.challenges_bonuses_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData", 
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

### gui.challenges.challenges_bonuses_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

### gui.challenges.challenges_bonuses_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

### gui.challenges.challenges_bonuses_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

### gui.challenges.challenges_bonuses_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

### gui.challenges.challenges_bonuses_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.challenges.challenges_bonuses_packers.TooltipData"
}

### gui.challenges.challenges_bonuses_packers.VEH_COMP_R_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.challenges.challenges_bonuses_packers.VehicleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ATSPG", 
    "HEAVY", 
    "LIGHT", 
    "MEDIUM", 
    "SPG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonus", 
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
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "isRent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentDays"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers._getVehicleUIData

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers._logger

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

### gui.challenges.challenges_bonuses_packers.first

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

### gui.challenges.challenges_bonuses_packers.getChallengesBonusPacker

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
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.getChallengesPostBattleBonusPacker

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
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.getDefaultBonusPackersMap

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

### gui.challenges.challenges_bonuses_packers.getIconResourceName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.getLocalizedBonusName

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.getRecruitInfo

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

### gui.challenges.challenges_bonuses_packers.getSingleVehicleForCustomization

- Kind: function
- Signature: (customization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customization"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.getUnicName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_bonuses_packers.viewitems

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

- gui.challenges.challenges_bonuses_packers.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.AttachmentsSetTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getCount (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getIsElite (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getIsInHangar (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getIsRent (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getOverlayType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getSkillsType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getStyleID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.getVehicleShortName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setCount (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setIsElite (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setIsInHangar (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setIsRent (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setOverlayType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setStyleID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusModel.setVehicleShortName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengeMainRewardTypes — INHERITS → challenges_common._Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesAttachmentsSetTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBPCoinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker.getTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._ChallengesCustomizationsBonusUIPacker__isLockedStyle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesCustomizationsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesGoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._ChallengesItemBonusUIPacker__getDescription (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesLootBoxBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleLootBoxBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattlePremiumBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPostBattleTmanTemplateBonusUIPacker — INHERITS → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesPremiumBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesSlotsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__getBonusImageName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._ChallengesTmanTemplateBonusUIPacker__packTmanSkills (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTmanTemplateBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._ChallengesTokenBonusUIPacker__packCrewBonusX3Token (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__fillVehicleInfo (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._ChallengesVehiclesBonusUIPacker__getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ChallengesVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Currency — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Currency.convertExternal (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Customization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.fini (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getItems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.init (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money._Money__convert (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money._copy (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money._setValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.apply (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.copy (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.exchange (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.extractMoneyDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.get (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getCurrency (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getNegative (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getPositive (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getSetCurrencies (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getShortage (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.getSignValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.hasMoney (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.isCompound (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.isDefined (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.isSet (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.items (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.iterallitems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.iteritems (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.makeFrom (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.makeMoney (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.replaceAll (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toAbs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toDictsList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toMoneyTuple (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toNonNegative (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.Money.toSignDict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.bpcoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.credits (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.crystal (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.currencies (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.equipCoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.eventCoin (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.Money.gold (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.SkillModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SkillModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SkillModel.getIsZero (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SkillModel.getName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SkillModel.setIsZero (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.SkillModel.setName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.SkillModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel._initialize (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TooltipData._asdict (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TooltipData._make (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.TooltipData._replace (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.challenges.challenges_bonuses_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.challenges.challenges_bonuses_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehicleType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.format (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.challenges.challenges_bonuses_packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.challenges.challenges_bonuses_packers.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.challenges.challenges_bonuses_packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.challenges.challenges_bonuses_packers — IMPORTS → copy (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers — IMPORTS → logging (Runtime module namespace reference)
- gui.challenges.challenges_bonuses_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:36Z | runtime_introspection | Read-only REPL inventory: 385 symbols and 371 relationships.
