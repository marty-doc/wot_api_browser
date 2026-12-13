# gui.battle_pass.battle_pass_bonuses_packers runtime API

- Module: gui.battle_pass.battle_pass_bonuses_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:29Z
- Symbols: 411
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_bonuses_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BATTLE_PASS_Q_CHAIN_BONUS_NAME", 
    "BATTLE_PASS_RANDOM_QUEST_BONUS_NAME", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BaseBonusUIPacker", 
    "BattlePassBerthsBonusPacker", 
    "BattlePassBlueprintsBonusPacker", 
    "BattlePassCustomizationsBonusPacker", 
    "BattlePassDossierBonusPacker", 
    "BattlePassFreeXPPacker", 
    "BattlePassGoodiesBonusPacker", 
    "BattlePassLootBoxBonusPacker", 
    "BattlePassPremiumDaysPacker", 
    "BattlePassSlotsBonusPacker", 
    "BattlePassStyleProgressTokenBonusPacker", 
    "BattlePassTokenBonusPacker", 
    "BattlePassVehiclesBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusModel", 
    "BonusUIPacker", 
    "CREW_BONUS_X3_TOKEN", 
    "CoinBonusPacker", 
    "CreditsBonus", 
    "CrewBookBonusUIPacker", 
    "Currency", 
    "CurrencyBP", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "DossierBonusUIPacker", 
    "ExtendedCrewBookBonusUIPacker", 
    "ExtendedCurrenciesBonusUIPacker", 
    "ExtendedCurrencyBonusUIPacker", 
    "ExtendedItemBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoldBonus", 
    "GoodiesBonusUIPacker", 
    "IOffersDataProvider", 
    "ItemBonusUIPacker", 
    "ItemHighlightTypes", 
    "Money", 
    "QuestChainBonusPacker", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RandomQuestBonusPacker", 
    "RewardItemModel", 
    "SelectBonusPacker", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusPacker", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "VehicleBonusModel", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_BattlePassFinalBonusPacker", 
    "_getCompensation", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "changeBonusTooltipData", 
    "contextmanager", 
    "copy", 
    "dependency", 
    "first", 
    "getBattlePassBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getOfferTokenByGift", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "getStyleForChapter", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "packSpecialTooltipData", 
    "processAttachmentsSetTokens", 
    "useBigAwardInjection", 
    "viewitems"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_Q_CHAIN_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_RANDOM_QUEST_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassBlueprintsBonusPacker__ICON_NAME_PREFIX", 
    "_BattlePassBlueprintsBonusPacker__INTELLIGENCE_BLUEPRINT", 
    "_getBonusModel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._createBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getLabel

- Kind: method
- Signature: (cls, customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getUserName

- Kind: method
- Signature: (cls, customizationItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_packIconBonusModel", 
    "_packSingleBoosterBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getContentId

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ICON_NAME_TEMPLATE", 
    "_STYLE_FIRST_LEVEL", 
    "_STYLE_MAX_LEVEL", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packSingleBonus", 
    "_rStyleProgression"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassTokenBonusPacker__packBattleBonusX5Token", 
    "_BattlePassTokenBonusPacker__packCrewBonusX3Token", 
    "_getTokenBonusPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packCrewBonusX3Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassVehiclesBonusUIPacker__fillVehicle", 
    "_BattlePassVehiclesBonusUIPacker__packCompensationTooltip", 
    "_getContentId", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__fillVehicle

- Kind: method
- Signature: (cls, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__packCompensationTooltip

- Kind: method
- Signature: (cls, compensationBonus, vehicle, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.battle_pass.battle_pass_bonuses_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

### gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

### gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Currency"
}

### gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContentId", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.battle_pass.battle_pass_bonuses_packers.GoldBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoldBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoldBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoldBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoldBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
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

### gui.battle_pass.battle_pass_bonuses_packers.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.Money"
}

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIsCollectionEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIsCollectionEntity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SelectBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker.getValue

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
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

### gui.battle_pass.battle_pass_bonuses_packers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.TooltipData"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassFinalBonusPacker__isBigImageUsed", 
    "_injectAwardID", 
    "setIsBigAward"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker._injectAwardID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker.setIsBigAward

- Kind: method
- Signature: (cls, isBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
}

### gui.battle_pass.battle_pass_bonuses_packers._getCompensation

- Kind: function
- Signature: (bonus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers._logger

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

### gui.battle_pass.battle_pass_bonuses_packers.changeBonusTooltipData

- Kind: function
- Signature: (bonusData, tooltipData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getBattlePassBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getSingleVehicleForCustomization

- Kind: function
- Signature: (customization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.getStyleForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.packSpecialTooltipData

- Kind: function
- Signature: (specialReward, specialRewardItems, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.processAttachmentsSetTokens

- Kind: function
- Signature: (bonuses, showAttachmentsSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.useBigAwardInjection

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_bonuses_packers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBerthsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassBlueprintsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._createBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassCustomizationsBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassDossierBonusPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassFreeXPPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packIconBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassGoodiesBonusPacker — INHERITS → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassLootBoxBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassPremiumDaysPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassSlotsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._isCollectionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassStyleProgressTokenBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._BattlePassTokenBonusPacker__packCrewBonusX3Token (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker._packToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__fillVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._BattlePassVehiclesBonusUIPacker__packCompensationTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BattlePassVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getIsCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getProbability (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getTooltipId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setIsCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setProbability (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setTooltipId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusModel.setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CoinBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.hasIconFormat (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CreditsBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedCurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ExtendedItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.getList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoldBonus.hasIconFormat (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoldBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money._Money__convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money._copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.apply (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.exchange (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.extractMoneyDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.get (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getCurrency (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getPositive (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getSetCurrencies (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getShortage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.getSignValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.hasMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.isCompound (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.isDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.isSet (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.items (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.iterallitems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.iteritems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.makeFrom (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.makeMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.replaceAll (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toAbs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toDictsList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toNonNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.Money.toSignDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.bpcoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.credits (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.crystal (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.currencies (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.equipCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.eventCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.Money.gold (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.QuestChainBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RandomQuestBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getItemType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getOverlayType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setItemType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setOverlayType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel.setUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SelectBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TooltipData._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TooltipData._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.TooltipData._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getIsElite (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setIsElite (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehicleBonusModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker._injectAwardID (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker.setIsBigAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_bonuses_packers — IMPORTS → copy (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_packers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:25Z | runtime_introspection | Read-only REPL inventory: 411 symbols and 390 relationships.
- 2026-12-13T12:19:29Z | runtime_introspection | Read-only REPL inventory: 411 symbols and 390 relationships.
