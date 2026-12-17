# comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:55Z
- Symbols: 432
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 101, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BonusTypes", 
    "BonusUIPacker", 
    "C11nProgressTokenBonus", 
    "COMP7_TOKEN_WEEKLY_REWARD_NAME", 
    "COMP7_TOOLTIPS", 
    "Comp7BonusModel", 
    "Comp7CrystalBonusPacker", 
    "Comp7CustomizationBonusUIPacker", 
    "Comp7DogTagUIPacker", 
    "Comp7DossierBonusUIPacker", 
    "Comp7OfferBonusUIPacker", 
    "Comp7SelectableRewardManager", 
    "Comp7StyleBonusModel", 
    "Comp7StyleProgressBonusUIPacker", 
    "Comp7TankmenBonusUIPacker", 
    "Comp7TokenWeeklyRewardUIPacker", 
    "Comp7VehicleBonusUIPacker", 
    "Comp7YearlyCrewBonusUIPacker", 
    "Comp7YearlyCustomizationsBonus", 
    "Comp7YearlyCustomizationsBonus2D", 
    "Comp7YearlyCustomizationsBonus3D", 
    "Comp7YearlyMetaOfferPacker", 
    "Comp7YearlySlotsBonus", 
    "Comp7YearlyStylePacker", 
    "ComponentViewType", 
    "CountableIntegralBonus", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "CustomizationsBonusHelper", 
    "DogTagComponentsUIPacker", 
    "DogTagType", 
    "DossierBonusUIPacker", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "R", 
    "SELECTABLE_BONUS_NAME", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TankmenBonus", 
    "TankmenBonusUIPacker", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BONUSES", 
    "_DOG_TAG_VIEW_TYPE_TO_DOG_TAG_TYPE_ENUM", 
    "_OFFER_REWARDS_ORDER", 
    "_QUALIFICATION_REWARDS_BONUSES_ORDER", 
    "_RANK_REWARDS_BONUSES_ORDER", 
    "_TOKENS_REWARDS_BONUSES_ORDER", 
    "_YEARLY_REWARDS_BONUSES_ORDER", 
    "_YEARLY_REWARD_META_BONUSES_ORDER", 
    "_getComp7BonusPackersMap", 
    "_getComp7YearlyBonuses", 
    "_getOfferRewardTokensSortKey", 
    "_getSortKey", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "componentConfigAdapter", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "first", 
    "getBonusType", 
    "getComp7BonusPacker", 
    "getComp7ProgressionStyleCamouflage", 
    "getComp7YearlyBonusPacker", 
    "getComp7YearlyMetaBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getFullUserName", 
    "getNationConfig", 
    "getNonQuestBonuses", 
    "getVehicleCrewReward", 
    "getWeeklyMissionsMapping", 
    "getWeeklyPBSBonusPacker", 
    "isComp7OfferYearlyRewardToken", 
    "logging", 
    "mergeBonuses", 
    "mergeOffers", 
    "offerRewardGiftToken", 
    "packQualificationRewardsQuestBonuses", 
    "packQuestBonuses", 
    "packRanksRewardsQuestBonuses", 
    "packSelectedRewardsBonuses", 
    "packTokensRewardsQuestBonuses", 
    "packYearlyRewardMetaView", 
    "packYearlyRewardVehicleBonuses", 
    "packYearlyRewardsBonuses", 
    "splitBonuses", 
    "splitDossierBonuses", 
    "tankmen", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "BADGE", 
    "BADGE_SUFFIX", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CREDITS", 
    "CREW", 
    "CREWBOOK", 
    "CRYSTAL", 
    "DELUXE_DEVICE", 
    "DOGTAG_BACKGROUND", 
    "DOGTAG_ENGRAVING", 
    "EQUIPMENT", 
    "EQUIP_COIN", 
    "NONE", 
    "OFFER", 
    "OPTIONAL_DEVICE", 
    "PREMIUM", 
    "RENT_VEHICLE", 
    "STYLE", 
    "STYLE_3D", 
    "STYLE_3D_PROGRESS", 
    "STYLE_PROGRESS", 
    "TOKEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOKEN_WEEKLY_REWARD_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getClaimed", 
    "getDogTagType", 
    "getGroupName", 
    "getIsPeriodic", 
    "getItem", 
    "getOverlayType", 
    "setClaimed", 
    "setDogTagType", 
    "setGroupName", 
    "setIsPeriodic", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getDogTagType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getGroupName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getIsPeriodic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setClaimed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setDogTagType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setGroupName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setIsPeriodic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_bonus_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ICON_NAME", 
    "_ICON_NAME_PROGRESSION", 
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker", 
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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "dogTagRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getBadgeTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_comp7Controller", 
    "_getToolTip", 
    "_itemsCache", 
    "_offersDataProvider", 
    "_pack", 
    "_selectableRewardManager"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Kind: method
- Signature: (cls, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCountPerToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "setBranchID", 
    "setProgressLevel", 
    "setStyleID"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.comp7_bonus_model.Comp7BonusModel"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setBranchID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setProgressLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setStyleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/comp7_style_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7StyleProgressBonusUIPacker__c11nService", 
    "_Comp7StyleProgressBonusUIPacker__getIcon", 
    "_Comp7StyleProgressBonusUIPacker__getLabel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "_packTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getIcon

- Kind: method
- Signature: (styleID, progressLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "styleID", 
      "progressLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getLabel

- Kind: method
- Signature: (camo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "camo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker", 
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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7TankmenBonusUIPacker__getTankmanGroupName", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._Comp7TankmenBonusUIPacker__getTankmanGroupName

- Kind: method
- Signature: (cls, tankmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tankmanData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker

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
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLabel", 
    "_packTooltip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker", 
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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker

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
    "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getGiftCount"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker._getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.CountableIntegralBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker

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
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus", 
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
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "data", 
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
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus", 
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
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBonusC11Item", 
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusC11Item

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getDogTagTooltip

- Kind: method
- Signature: (cls, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTagRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "dogTagRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TOOLTIPS_CONSTANTS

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TankmanInfoRecord", 
    "_makeTmanInfoByDescr", 
    "formatValue", 
    "getCount", 
    "getIcon", 
    "getTankmenData", 
    "getTankmenDataForCrew", 
    "getTankmenGroups", 
    "getTooltipIcon"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._makeTmanInfoByDescr

- Kind: method
- Signature: (cls, td)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "td"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenDataForCrew

- Kind: method
- Signature: (cls, vehCD, roleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehCD", 
      "roleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker", 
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
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._TOKENS_REWARDS_BONUSES_ORDER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getComp7BonusPackersMap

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getComp7YearlyBonuses

- Kind: function
- Signature: (specificCustomization=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "specificCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getOfferRewardTokensSortKey

- Kind: function
- Signature: (order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "order"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._getSortKey

- Kind: function
- Signature: (order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "order"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer._logger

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.createTooltipData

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.first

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getBonusType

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7BonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7ProgressionStyleCamouflage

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7YearlyBonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getComp7YearlyMetaBonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getDefaultBonusPackersMap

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getFullUserName

- Kind: function
- Signature: (nationID, firstNameID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "firstNameID", 
      "lastNameID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getNationConfig

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getNonQuestBonuses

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getVehicleCrewReward

- Kind: function
- Signature: (vehiclesReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesReward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getWeeklyMissionsMapping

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
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.getWeeklyPBSBonusPacker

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.isComp7OfferYearlyRewardToken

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_quest_helpers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.mergeOffers

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.offerRewardGiftToken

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packQualificationRewardsQuestBonuses

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "bonusPacker", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packRanksRewardsQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "quest", 
      "periodicQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packSelectedRewardsBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packTokensRewardsQuestBonuses

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packYearlyRewardMetaView

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packYearlyRewardVehicleBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.packYearlyRewardsBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_packer.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.splitBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.splitDossierBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.viewitems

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.viewvalues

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

- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.C11nProgressTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getClaimed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getDogTagType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getIsPeriodic (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.getOverlayType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setClaimed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setDogTagType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setIsPeriodic (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel.setOverlayType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7BonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CrystalBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker._packDogTag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DogTagUIPacker — INHERITS → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7SelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel.setStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleBonusModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.comp7_bonus_model.Comp7BonusModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._Comp7StyleProgressBonusUIPacker__getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._Comp7TankmenBonusUIPacker__getTankmanGroupName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TankmenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7TokenWeeklyRewardUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7VehicleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCrewBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TankmenBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus2D — INHERITS → gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus3D — INHERITS → gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyCustomizationsBonus — INHERITS → gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker._getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyMetaOfferPacker — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7OfferBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlySlotsBonus — INHERITS → gui.server_events.bonuses.CountableIntegralBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7YearlyStylePacker — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Comp7StyleProgressBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType.getTabIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CountableIntegralBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._make (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.context (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.level (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusC11Item (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagComponentsUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DogTagType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TankmenBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._make (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — IMPORTS → items.tankmen (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:55Z | runtime_introspection | Read-only REPL inventory: 432 symbols and 398 relationships.
