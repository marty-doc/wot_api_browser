# gui.impl.lobby.personal_missions_30.bonus_packers runtime API

- Module: gui.impl.lobby.personal_missions_30.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:30Z
- Symbols: 374
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_missions_30.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusUIPacker", 
    "CREW_BOOK_RARITY", 
    "CrewBookBonusUIPacker", 
    "CrewBooksBonus", 
    "Currency", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "CustomizationsBonus", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GoodiesBonusUIPacker", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "IconBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonus", 
    "LAST_ORDER", 
    "PM3BlueprintBonusUIPacker", 
    "PM3CrewBookBonusUIPacker", 
    "PM3CustomizationBonusUIPacker", 
    "PM3DashboardCustomizationBonusUIPacker", 
    "PM3DossierBonusUIPacker", 
    "PM3GoodiesBonusUIPacker", 
    "PM3ItemBonusUIPacker", 
    "PM3PremiumPacker", 
    "PM3TmanTemplateBonusPacker", 
    "PM3TokenBonusUIPacker", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_POINTS_TOKEN", 
    "PREMIUM_ENTITLEMENTS", 
    "PawnedBonusPacker", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "REWARDS_ORDER", 
    "Rarity", 
    "SimpleBonus", 
    "SimpleBonusUIPacker", 
    "StyleBonusModel", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateTokensBonus", 
    "TokenBonusUIPacker", 
    "TokensBonus", 
    "TooltipData", 
    "UmgRewardModel", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getItemTypeID", 
    "getLocalizedBonusName", 
    "getNotificationBonusOrder", 
    "getRecruitInfo", 
    "getRewardOrder", 
    "getSingleVehicleForCustomization", 
    "isPMPoints", 
    "logging", 
    "missions_helper", 
    "packMissionsBonusModelAndTooltipData", 
    "parseComplexToken", 
    "typing", 
    "viewitems"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintsBonusSubtypes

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

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency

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

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.Currency"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext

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

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus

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

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DOSSIER_BADGE_ICON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DOSSIER_BADGE_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GUI_ITEM_TYPE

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

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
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

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.LAST_ORDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_blueprintsChecker", 
    "_getNationalLabel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._blueprintsChecker

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._getNationalLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3CrewBookBonusUIPacker__itemsCache", 
    "_crewBooksChecker", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._crewBooksChecker

- Kind: method
- Signature: (cls, book)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PM3DashboardCustomizationBonusUIPacker__c11n", 
    "_customizationsChecker", 
    "_getBonusModel", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._customizationsChecker

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dossierChecker", 
    "_packAchievements", 
    "_packBadges"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._dossierChecker

- Kind: method
- Signature: (badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_itemsChecker", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._itemsChecker

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PM3PremiumPacker__PREMIUM_YEAR", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3TmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._PM3TmanTemplateBonusPacker__packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PM3TokenBonusUIPacker__isOperationCompleted", 
    "_pack", 
    "_tokensChecker", 
    "setIsOperationCompleted"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._tokensChecker

- Kind: method
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker.setIsOperationCompleted

- Kind: method
- Signature: (cls, isOperationCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM_BRANCH_TO_FREE_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PM_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLE_3D_REWARD_NAME", 
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getWrappedBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker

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

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData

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

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsLocked", 
    "setIsLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel"
}

### gui.impl.lobby.personal_missions_30.bonus_packers._logger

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

### gui.impl.lobby.personal_missions_30.bonus_packers.getBonusPacker

- Kind: function
- Signature: (isRewardScreen=False, isOperationCompleted=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getLocalizedBonusName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getNotificationBonusOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getRewardOrder

- Kind: function
- Signature: (rewardName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.getSingleVehicleForCustomization

- Kind: function
- Signature: (customization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.isPMPoints

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.packMissionsBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.parseComplexToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.bonus_packers.viewitems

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

- gui.impl.lobby.personal_missions_30.bonus_packers.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CrewBooksBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._blueprintsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._getNationalLabel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._crewBooksChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3CustomizationBonusUIPacker — INHERITS → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._customizationsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DashboardCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._dossierChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._itemsChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3PremiumPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._PM3TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TmanTemplateBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker._tokensChecker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker.setIsOperationCompleted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM3TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.PawnedBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.format (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getContext (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isEqual (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.setValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.updateContext (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.getId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel.setId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.StyleBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TmanTemplateTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.bonus_packers.UmgRewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.bonus_packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.bonus_packers — IMPORTS → gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:54Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 356 relationships.
- 2026-12-13T12:24:30Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 356 relationships.
