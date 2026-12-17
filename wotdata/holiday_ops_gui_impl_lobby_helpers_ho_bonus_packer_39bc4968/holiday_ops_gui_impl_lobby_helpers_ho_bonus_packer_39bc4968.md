# holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer runtime API

- Module: holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:01Z
- Symbols: 545
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 134, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BLUEPRINT_NATION_ORDER", 
    "BaseBonusUIPacker", 
    "BattlePassCustomizationsBonusPacker", 
    "BonusModel", 
    "BonusUIPacker", 
    "BundleRewardItemModel", 
    "CREEBOOK_NATION_ORDER", 
    "CREW_BOOK_TYPES", 
    "CelebrityQuestTokenParts", 
    "CollapseInscriptionBonusPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "DossierBonusUIPacker", 
    "EPIC_AWARD_SIZE", 
    "EntitlementBonusUIPacker", 
    "ExtendedBlueprintBonusUIPacker", 
    "GUEST_ECONOMIC_BONUS_ID", 
    "GUI_ITEM_TYPE", 
    "GuestRewardItemModel", 
    "GuestsQuestsTokens", 
    "HOATMReward", 
    "HOBaseBonusUIPacker", 
    "HOCelebrityTokenBonusUIPacker", 
    "HOChallengeTmanTemplateBonusPacker", 
    "HOCurrenciesBonusUIPacker", 
    "HOCustomization3Dand2DbonusUIPacker", 
    "HODossierBonusUIPacker", 
    "HOPetsBonusUIPacker", 
    "HOPiggyBankCustomizationBonusUIPacker", 
    "HOPremVehiclesBonusUIPacker", 
    "HORandomResourceBonusUIPacker", 
    "HOTmanTemplateBonusPacker", 
    "HOTokenBonusUIPacker", 
    "HOToyBonusUIPacker", 
    "HOToyBonusUIPackerExtra", 
    "HOVehicleCompensationBonusUIPacker", 
    "HOVehiclesBonusUIPacker", 
    "HO_TOOLTIPS", 
    "HoToyIconBonusModel", 
    "HolidayOps", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "IconBonusModel", 
    "LARGE_AWARD_SIZE", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MEDIUM_AWARD_SIZE", 
    "ProgressRewardItemModel", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RewardItemModel", 
    "RewardsModel", 
    "SackLootBox", 
    "SackRewardModel", 
    "SimpleBonus", 
    "SimpleBonusUIPacker", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokenType", 
    "TooltipData", 
    "VEHICLE_RENT_ICON_POSTFIX", 
    "VEH_COMP_R_ID", 
    "VehicleBonusModel", 
    "VehicleCompensationModel", 
    "VehiclesBonusUIPacker", 
    "_CHALLENGE_BONUSES_ORDER", 
    "_GUEST_BONUSES_ORDER", 
    "_HOCelebrityCustomizationBonusUIPacker", 
    "_HOChallengeCustomizationBonusUIPacker", 
    "_HOCustomizationBonusUIPacker", 
    "_HOCustomizationCollapsedBonusUIPacker", 
    "_HOLevelUpCustomizationBonusUIPacker", 
    "_HOSackCustomizationBonusUIPacker", 
    "_HOSackRandomBonusUIPacker", 
    "_HOSackRewardCustomizationBonusUIPacker", 
    "_HO_LEVELUP_BONUSES_ORDER", 
    "_logger", 
    "_prepareBonuses", 
    "absolute_import", 
    "backport", 
    "challengeQuestBonusSortOrder", 
    "createDiscountBonusModel", 
    "createTooltipData", 
    "defaultdict", 
    "dependency", 
    "first", 
    "formatEliteVehicle", 
    "formatedBonusSortOrder", 
    "getAdvancedBonusName", 
    "getChallengeBonusPacker", 
    "getCoinToken", 
    "getDefaultBonusPackersMap", 
    "getHOBonusPacker", 
    "getHOCelebityGuestAwardsBonusPacker", 
    "getHOCelebrityGuestRewardBonuses", 
    "getHOCoins", 
    "getHOLevelUpBonusSortOrder", 
    "getHOMarketplaceAwardsBonusPacker", 
    "getHOMarketplaceAwardsCollapsedBonusPacker", 
    "getHOMarketplaceRewardBonuses", 
    "getHORandomsBonusPacker", 
    "getHOSackBonusPacker", 
    "getHolidayOpsSetting", 
    "getIconResourceName", 
    "getLevelUpBonusPacker", 
    "getLevelUpHugeBonusPacker", 
    "getLocalizedBonusName", 
    "getMasteryProgressionBonusPacker", 
    "getNYSackRewardBonusPacker", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getPiggyBankBonusPacker", 
    "getRecruitInfo", 
    "guestQuestBonusSortOrder", 
    "int2roman", 
    "isBonusInOrder", 
    "listvalues", 
    "logging", 
    "lzip", 
    "makeTooltip", 
    "packBonusModelAndTooltipData", 
    "parseComplexToken", 
    "str", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.AWARDS_SIZES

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createBonusModel", 
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_getUserName", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getLabel

- Kind: method
- Signature: (cls, customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "customizationItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getUserName

- Kind: method
- Signature: (cls, customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "customizationItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker", 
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
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIntCD", 
    "setIntCD"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/bundle_reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/bundle_reward_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/bundle_reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CollapseInscriptionBonusPacker__needCollapse", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._CollapseInscriptionBonusPacker__needCollapse

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentHOConstants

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "achievement", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "bonus", 
      "dossierIconName", 
      "dossierNamePostfix", 
      "dossierValue", 
      "dossierLabel", 
      "recordName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EPIC_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EntitlementBonusUIPacker__packCommonEntitlement", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._EntitlementBonusUIPacker__packCommonEntitlement

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUEST_ECONOMIC_BONUS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUI_ITEM_TYPE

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getHasNewActivity", 
    "getIconBig", 
    "getIconSmall", 
    "getIntCD", 
    "setHasNewActivity", 
    "setIconBig", 
    "setIconSmall", 
    "setIntCD"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getHasNewActivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setHasNewActivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/guest_reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOCelebrityTokenBonusUIPacker__getTooltipId", 
    "_HOCelebrityTokenBonusUIPacker__packEmptyToolTipData", 
    "_HOCelebrityTokenBonusUIPacker__packHOCelebrityActionToken", 
    "_HOCelebrityTokenBonusUIPacker__packHOChallengeMission", 
    "_HOCelebrityTokenBonusUIPacker__packHOEconomicToken", 
    "_HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToken", 
    "_HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToolTipData", 
    "_HOCelebrityTokenBonusUIPacker__packHOMarketplaceUnlockToken", 
    "_HOCelebrityTokenBonusUIPacker__packHOSackOwnerUnlockToken", 
    "_HOCelebrityTokenBonusUIPacker__packUnlockBonusToken", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers", 
    "_hasUniqueModel", 
    "challengeTokenTypeMap"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__getTooltipId

- Kind: method
- Signature: (cls, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packEmptyToolTipData

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOCelebrityActionToken

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOChallengeMission

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOEconomicToken

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToken

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToolTipData

- Kind: method
- Signature: (cls, complexToken, token, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOMarketplaceUnlockToken

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOSackOwnerUnlockToken

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packUnlockBonusToken

- Kind: method
- Signature: (cls, bonus, rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "rewardName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "complexToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._hasUniqueModel

- Kind: method
- Signature: (cls, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isBigImageUsed", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packSingleBonus", 
    "_packStyle"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packStyle

- Kind: method
- Signature: (cls, packed, is3Dstyle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "packed", 
      "is3Dstyle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getAchievementLabel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker._getAchievementLabel

- Kind: method
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createUINameWithPrem"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker._createUINameWithPrem

- Kind: method
- Signature: (cls, bonus, isRent, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "isRent", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOTmanTemplateBonusPacker__getBonusImageName", 
    "_HOTmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_injectAwardID", 
    "_isBigImageUsed", 
    "_pack"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "recruitInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._injectAwardID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOTokenBonusUIPacker__getTooltipData", 
    "_HOTokenBonusUIPacker__packMasteryDiscountToken", 
    "_HOTokenBonusUIPacker__packVariadicDiscounts", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers", 
    "_hasUniqueModel", 
    "_itemsCache", 
    "_pack", 
    "_packTokenWithUniqueModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__getTooltipData

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packMasteryDiscountToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packVariadicDiscounts

- Kind: method
- Signature: (cls, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "complexToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._hasUniqueModel

- Kind: method
- Signature: (cls, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._packTokenWithUniqueModel

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOToyBonusUIPacker__hoController", 
    "_HOToyBonusUIPacker__mergeToys", 
    "_getBigImageSize", 
    "_getContentId", 
    "_getImageSize", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys

- Kind: method
- Signature: (cls, toys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "toys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getBigImageSize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getImageSize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, toyId, count, newCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "toyId", 
      "count", 
      "newCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImageSize"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra._getImageSize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "packCompensation"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker.packCompensation

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_HOVehiclesBonusUIPacker__fillVehicle", 
    "_createUINameWithPrem", 
    "_getContentId", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__convertCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle, tooltipData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle", 
      "tooltipData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__fillVehicle

- Kind: method
- Signature: (cls, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._createUINameWithPrem

- Kind: method
- Signature: (cls, bonus, isRent, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "isRent", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HO_TOOLTIPS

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBigIcon", 
    "getIsNew", 
    "getToyID", 
    "setBigIcon", 
    "setIsNew", 
    "setToyID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getToyID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setToyID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/ho_toy_icon_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.LARGE_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.MEDIUM_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIconName", 
    "getIntCD", 
    "getRarity", 
    "setIcon", 
    "setIconName", 
    "setIntCD", 
    "setRarity"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.bonuses.discount_bonus_model.DiscountBonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/progress_reward_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "SIZE_ADAPTIVE", 
    "SIZE_BIG", 
    "SIZE_SMALL", 
    "_initialize", 
    "getBigIcon", 
    "getIcon", 
    "getId", 
    "getIsCollectionEntity", 
    "getItem", 
    "getItemType", 
    "getOverlayType", 
    "getType", 
    "getUserName", 
    "setBigIcon", 
    "setIcon", 
    "setId", 
    "setIsCollectionEntity", 
    "setItem", 
    "setItemType", 
    "setOverlayType", 
    "setType", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIsCollectionEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIsCollectionEntity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/reward_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsReceived", 
    "setIsReceived"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/rewards_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.getIsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/rewards_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.setIsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/marketplace/rewards_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackLootBox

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getItemType", 
    "setItemType"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/sack_reward_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/sack_reward_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/sack_reward_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TOKEN_VARIADIC_DISCOUNT_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TOOLTIPS_CONSTANTS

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MASTERY", 
    "SIMPLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VEHICLE_RENT_ICON_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VEH_COMP_R_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/vehicle_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "compensatedItem", 
    "getCompensatedItemType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.vehicle_bonus_model.VehicleBonusModel"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/vehicle_compensation_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.compensatedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.getCompensatedItemType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lootboxes/vehicle_compensation_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker", 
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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_HOChallengeCustomizationBonusUIPacker__preformat", 
    "_createBonusModel", 
    "_getBonusModel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._HOChallengeCustomizationBonusUIPacker__preformat

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_HOCustomizationCollapsedBonusUIPacker__preformat", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._HOCustomizationCollapsedBonusUIPacker__preformat

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createBonusModel", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._prepareBonuses

- Kind: function
- Signature: (bonuses, packer, bonusCatchers, sortKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonuses", 
      "packer", 
      "bonusCatchers", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.challengeQuestBonusSortOrder

- Kind: function
- Signature: (bonusItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.createDiscountBonusModel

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
    "filename": "holiday_ops/scripts/client/holiday_ops/variadic_discount.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.first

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.formatEliteVehicle

- Kind: function
- Signature: (isElite, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isElite", 
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/rewards_helper.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.formatedBonusSortOrder

- Kind: function
- Signature: (bonus, bonusOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "bonusOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getAdvancedBonusName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "addGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getChallengeBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getCoinToken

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getDefaultBonusPackersMap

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOCelebityGuestAwardsBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOCelebrityGuestRewardBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rewards", 
      "sortKey", 
      "excludeTokensChecker"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOCoins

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOLevelUpBonusSortOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOMarketplaceAwardsBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOMarketplaceAwardsCollapsedBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOMarketplaceRewardBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "isMerge", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHORandomsBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHOSackBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getIconResourceName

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getLevelUpBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getLevelUpHugeBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getLocalizedBonusName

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getMasteryProgressionBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getNYSackRewardBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getNationLessName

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
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getNonQuestBonuses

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
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getPiggyBankBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.getRecruitInfo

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.guestQuestBonusSortOrder

- Kind: function
- Signature: (bonusItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.int2roman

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.isBonusInOrder

- Kind: function
- Signature: (bonus, bonusOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "bonusOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "packer", 
      "tooltipsData", 
      "bonusCatchers", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.parseComplexToken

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "table"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.viewitems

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

### holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.viewvalues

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
    "first_line": 296, 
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

- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BattlePassCustomizationsBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getIsCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getProbability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setIsCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setProbability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.BundleRewardItemModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._CollapseInscriptionBonusPacker__needCollapse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CollapseInscriptionBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.Customization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.context (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.level (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._EntitlementBonusUIPacker__packCommonEntitlement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.EntitlementBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ExtendedBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getHasNewActivity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setHasNewActivity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestRewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOATMReward — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__getTooltipId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packEmptyToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOCelebrityActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOChallengeMission (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOEconomicToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOLootboxCoinToolTipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOMarketplaceUnlockToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packHOSackOwnerUnlockToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._HOCelebrityTokenBonusUIPacker__packUnlockBonusToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker._hasUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCelebrityTokenBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOChallengeTmanTemplateBonusPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker._packStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker._getAchievementLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HODossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPetsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPiggyBankCustomizationBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker._createUINameWithPrem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOPremVehiclesBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HORandomResourceBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._HOTmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._injectAwardID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTmanTemplateBonusPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__getTooltipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packMasteryDiscountToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._HOTokenBonusUIPacker__packVariadicDiscounts (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._hasUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker._packTokenWithUniqueModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra._getImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPackerExtra — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getBigImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getImageSize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker.packCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehicleCompensationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._HOVehiclesBonusUIPacker__fillVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._createUINameWithPrem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HO_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getIsNew (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.getToyID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setIsNew (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel.setToyID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HoToyIconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.getRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIconName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setIntCD (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel.setRarity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.ProgressRewardItemModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.bonuses.discount_bonus_model.DiscountBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getOverlayType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setBigIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setOverlayType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.getIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel.setIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackLootBox — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.getItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel.setItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SackRewardModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.carouselFormat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formatValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.formattedList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getCompensationReason (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getContext (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getIconResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isEqual (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.updateContext (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.getUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconBig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setIconSmall (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel.setUserName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TokenType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isSpecial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.isWulfTooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialAlias (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.specialArgs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData.tooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getIsElite (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setIsElite (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleBonusModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.getCompensatedItemType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel.compensatedItem (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehicleCompensationModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_pass.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCelebrityCustomizationBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._HOChallengeCustomizationBonusUIPacker__preformat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOChallengeCustomizationBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._HOCustomizationCollapsedBonusUIPacker__preformat (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationCollapsedBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOCustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOLevelUpCustomizationBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOCustomization3Dand2DbonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRandomBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._createBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer._HOSackRewardCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.decode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.encode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.endswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.find (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.format_map (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.index (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isidentifier (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.isprintable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.join (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.maketrans (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.partition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rfind (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rpartition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.rsplit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.splitlines (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.startswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — DECLARES_METHOD → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str.translate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:01Z | runtime_introspection | Read-only REPL inventory: 545 symbols and 496 relationships.
