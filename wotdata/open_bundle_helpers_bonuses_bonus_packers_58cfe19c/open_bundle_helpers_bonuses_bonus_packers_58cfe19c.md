# open_bundle.helpers.bonuses.bonus_packers runtime API

- Module: open_bundle.helpers.bonuses.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:50Z
- Symbols: 257
- Resources: 0

## Runtime symbols

### open_bundle.helpers.bonuses.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ATTACHMENTS_TOKEN_NAME", 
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
    "CrewBookBonusUIPacker", 
    "CrewSkinBonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "CurrencyBP", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoodiesBonusUIPacker", 
    "IItemsCache", 
    "IOpenBundleController", 
    "ItemBonusUIPacker", 
    "OpenBundleAttachmentsSetTokenBonusPacker", 
    "OpenBundleBPCoinBonusUIPacker", 
    "OpenBundleBlueprintBonusUIPacker", 
    "OpenBundleCrewBookBonusUIPacker", 
    "OpenBundleCrewSkinBonusUIPacker", 
    "OpenBundleCurrenciesBonusUIPacker", 
    "OpenBundleCurrencyBonusUIPacker", 
    "OpenBundleCustomizationsBonusUIPacker", 
    "OpenBundleGoodiesBonusUIPacker", 
    "OpenBundleItemBonusUIPacker", 
    "OpenBundleLootBoxBonusUIPacker", 
    "OpenBundlePremiumBonusUIPacker", 
    "OpenBundleSlotsBonusUIPacker", 
    "OpenBundleTmanTemplateBonusUIPacker", 
    "OpenBundleTokenBonusUIPacker", 
    "OpenBundleVehiclesBonusUIPacker", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VehicleType", 
    "VehiclesBonusUIPacker", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "composeBonuses", 
    "dependency", 
    "findVehicleCD", 
    "getDefaultBonusPackersMap", 
    "getNonQuestBonuses", 
    "getOpenBundleBonusPacker", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "getUnicName", 
    "hideInvisible", 
    "logging", 
    "mergeBonuses", 
    "packBonusModelAndTooltipData", 
    "parseAttachmentsSetToken", 
    "processAttachmentsSetTokens", 
    "sortBonuses", 
    "splitBonuses", 
    "typing", 
    "viewitems"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.ATTACHMENTS_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus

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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus", 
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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker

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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle.helpers.bonuses.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BlueprintsBonusSubtypes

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

### open_bundle.helpers.bonuses.bonus_packers.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getDescription", 
    "getId", 
    "getIsElite", 
    "getIsInHangar", 
    "getIsRent", 
    "getLevel", 
    "getOverlayType", 
    "getStyleID", 
    "getType", 
    "getVehicleShortName", 
    "setCount", 
    "setDescription", 
    "setId", 
    "setIsElite", 
    "setIsInHangar", 
    "setIsRent", 
    "setLevel", 
    "setOverlayType", 
    "setStyleID", 
    "setType", 
    "setVehicleShortName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsInHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsRent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setStyleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/bonus_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.Currency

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

### open_bundle.helpers.bonuses.bonus_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.Currency", 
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

### open_bundle.helpers.bonuses.bonus_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.Currency", 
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

### open_bundle.helpers.bonuses.bonus_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.Currency", 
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

### open_bundle.helpers.bonuses.bonus_packers.CurrencyBP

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

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext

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

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext", 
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

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext", 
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

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext", 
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

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext"
}

### open_bundle.helpers.bonuses.bonus_packers.GUI_ITEM_TYPE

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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache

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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache"
}

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache", 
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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache", 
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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache"
}

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache", 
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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache", 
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

### open_bundle.helpers.bonuses.bonus_packers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IItemsCache"
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController"
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController"
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker.getTooltip

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenBundleCustomizationsBonusUIPacker__isLockedStyle", 
    "_OpenBundleCustomizationsBonusUIPacker__itemsCache", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._OpenBundleCustomizationsBonusUIPacker__isLockedStyle

- Kind: method
- Signature: (cls, bonus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenBundleTmanTemplateBonusUIPacker__getBonusImageName", 
    "_OpenBundleTmanTemplateBonusUIPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._OpenBundleTmanTemplateBonusUIPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "recruitInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._OpenBundleTmanTemplateBonusUIPacker__packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenBundleTokenBonusUIPacker__packBattleBonusX5Token", 
    "_OpenBundleTokenBonusUIPacker__packCrewBonusX3Token", 
    "_getTokenBonusPackers", 
    "_getTooltipsPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._OpenBundleTokenBonusUIPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._OpenBundleTokenBonusUIPacker__packCrewBonusX3Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_OpenBundleVehiclesBonusUIPacker__fillVehicleInfo", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._OpenBundleVehiclesBonusUIPacker__fillVehicleInfo

- Kind: method
- Signature: (cls, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker", 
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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.PREMIUM_ENTITLEMENTS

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

### open_bundle.helpers.bonuses.bonus_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TOOLTIPS_CONSTANTS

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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.TooltipData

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

### open_bundle.helpers.bonuses.bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData", 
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

### open_bundle.helpers.bonuses.bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData", 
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

### open_bundle.helpers.bonuses.bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData", 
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

### open_bundle.helpers.bonuses.bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData"
}

### open_bundle.helpers.bonuses.bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData"
}

### open_bundle.helpers.bonuses.bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData"
}

### open_bundle.helpers.bonuses.bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData"
}

### open_bundle.helpers.bonuses.bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.TooltipData"
}

### open_bundle.helpers.bonuses.bonus_packers.VehicleType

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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker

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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker", 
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

### open_bundle.helpers.bonuses.bonus_packers._logger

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

### open_bundle.helpers.bonuses.bonus_packers.composeBonuses

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.findVehicleCD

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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.getDefaultBonusPackersMap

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

### open_bundle.helpers.bonuses.bonus_packers.getNonQuestBonuses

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

### open_bundle.helpers.bonuses.bonus_packers.getOpenBundleBonusPacker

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
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.getRecruitInfo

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

### open_bundle.helpers.bonuses.bonus_packers.getSingleVehicleForCustomization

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

### open_bundle.helpers.bonuses.bonus_packers.getUnicName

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

### open_bundle.helpers.bonuses.bonus_packers.hideInvisible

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

### open_bundle.helpers.bonuses.bonus_packers.mergeBonuses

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

### open_bundle.helpers.bonuses.bonus_packers.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.parseAttachmentsSetToken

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
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.processAttachmentsSetTokens

- Kind: function
- Signature: (bonuses, showAttachmentsSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonuses", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_packers.sortBonuses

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

### open_bundle.helpers.bonuses.bonus_packers.splitBonuses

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

### open_bundle.helpers.bonuses.bonus_packers.viewitems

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

- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.AttachmentsSetTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel._initialize (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getCount (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsElite (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsInHangar (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getIsRent (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getLevel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getOverlayType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getStyleID (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.getVehicleShortName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setCount (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsElite (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsInHangar (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setIsRent (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setLevel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setOverlayType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setStyleID (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusModel.setVehicleShortName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.Currency — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.Currency.convertExternal (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.Currency — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.Currency — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.fini (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.init (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.update (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.items (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.IItemsCache.waitForSync (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleAttachmentsSetTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBPCoinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker.getTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._OpenBundleCustomizationsBonusUIPacker__isLockedStyle (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleCustomizationsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleGoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleLootBoxBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundlePremiumBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleSlotsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._OpenBundleTmanTemplateBonusUIPacker__getBonusImageName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._OpenBundleTmanTemplateBonusUIPacker__packTmanTemplateToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTmanTemplateBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._OpenBundleTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._OpenBundleTokenBonusUIPacker__packCrewBonusX3Token (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker._packToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._OpenBundleVehiclesBonusUIPacker__fillVehicleInfo (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.OpenBundleVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TooltipData._make (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.TooltipData._replace (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — DECLARES_PROPERTY → open_bundle.helpers.bonuses.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- open_bundle.helpers.bonuses.bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.VehicleType — INHERITS → enum.Enum (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_packers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.helpers.bonuses.bonus_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.helpers.bonuses.bonus_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.helpers.bonuses.bonus_packers — IMPORTS → logging (Runtime module namespace reference)
- open_bundle.helpers.bonuses.bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:50Z | runtime_introspection | Read-only REPL inventory: 257 symbols and 238 relationships.
