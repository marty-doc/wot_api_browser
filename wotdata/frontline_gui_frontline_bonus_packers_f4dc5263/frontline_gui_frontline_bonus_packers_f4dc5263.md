# frontline.gui.frontline_bonus_packers runtime API

- Module: frontline.gui.frontline_bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:24Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### frontline.gui.frontline_bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BattlePassPointsBonusPacker", 
    "BonusUIPacker", 
    "ClaimState", 
    "CrewBookBonusUIPacker", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "EPIC_SELECT_BONUS_NAME", 
    "EPIC_SKILL_TOKEN_NAME", 
    "FRONTLINE_BONUSES_ORDER", 
    "FrontlineAbilityTokenPacker", 
    "FrontlineBattlePassPointsBonusPacker", 
    "FrontlineCrewBookBonusPacker", 
    "FrontlineCrystalBonusPacker", 
    "FrontlineCustomizationBonusPacker", 
    "FrontlineGoodiesBonusPacker", 
    "FrontlineRewardModel", 
    "FrontlineSkillBonus", 
    "FrontlineTokenBonusPacker", 
    "GoodiesBonusUIPacker", 
    "SimpleBonusUIPacker", 
    "TooltipData", 
    "_keySortOrder", 
    "absolute_import", 
    "createTooltipData", 
    "getDefaultBonusPackersMap", 
    "getFrontlineBonusPacker", 
    "packBonusModelAndTooltipData", 
    "typing"
  ]
}

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker"
}

### frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker"
}

### frontline.gui.frontline_bonus_packers.BonusUIPacker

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

### frontline.gui.frontline_bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.BonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.ClaimState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CLAIMABLE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker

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

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.Currency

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

### frontline.gui.frontline_bonus_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

### frontline.gui.frontline_bonus_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

### frontline.gui.frontline_bonus_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.Currency"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.EPIC_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.frontline_bonus_packers.EPIC_SKILL_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker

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
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker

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
    "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker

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

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_packSingleBonus", 
    "getToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker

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
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packIconBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getClaimState", 
    "getId", 
    "getOverlayType", 
    "getType", 
    "setClaimState", 
    "setId", 
    "setOverlayType", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getClaimState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setClaimState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineRewardModel"
}

### frontline.gui.frontline_bonus_packers.FrontlineSkillBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

### frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker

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

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker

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

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker"
}

### frontline.gui.frontline_bonus_packers.TooltipData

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

### frontline.gui.frontline_bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.frontline_bonus_packers.TooltipData"
}

### frontline.gui.frontline_bonus_packers._keySortOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.frontline_bonus_packers.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.frontline_bonus_packers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.frontline_bonus_packers.getFrontlineBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.frontline_bonus_packers.packBonusModelAndTooltipData

- Kind: function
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

- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BattlePassPointsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.ClaimState — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.Currency — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.Currency.convertExternal (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineAbilityTokenPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineBattlePassPointsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrewBookBonusPacker — INHERITS → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker.getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCrystalBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineCustomizationBonusPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker._packIconBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineGoodiesBonusPacker — INHERITS → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel._initialize (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getClaimState (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getOverlayType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.getType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setClaimState (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setOverlayType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineRewardModel.setType (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineRewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineSkillBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.FrontlineTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.TooltipData._asdict (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.TooltipData._make (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_METHOD → frontline.gui.frontline_bonus_packers.TooltipData._replace (Runtime class dictionary)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_PROPERTY → frontline.gui.frontline_bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_PROPERTY → frontline.gui.frontline_bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_PROPERTY → frontline.gui.frontline_bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_PROPERTY → frontline.gui.frontline_bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData — DECLARES_PROPERTY → frontline.gui.frontline_bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- frontline.gui.frontline_bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.frontline_bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:36Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 86 relationships.
- 2026-12-13T12:17:24Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 86 relationships.
