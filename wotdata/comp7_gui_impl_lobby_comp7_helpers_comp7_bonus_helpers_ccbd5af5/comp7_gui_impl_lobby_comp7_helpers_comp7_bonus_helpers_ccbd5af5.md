# comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:47Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "BADGES_BLOCK", 
    "BonusTypes", 
    "C11nProgressTokenBonus", 
    "ComponentViewType", 
    "Currency", 
    "CustomizationsBonusHelper", 
    "DossierBonus", 
    "GUI_ITEM_TYPE", 
    "PREMIUM_ENTITLEMENTS", 
    "SELECTABLE_BONUS_NAME", 
    "_BONUS_HELPERS_MAP", 
    "_BaseBonusHelper", 
    "_CreditsBonusHelper", 
    "_CrewBooksBonusHelper", 
    "_CrystalBonusHelper", 
    "_DogTagBonusHelper", 
    "_DossierBonusHelper", 
    "_EquipCoinBonusHelper", 
    "_GoodiesBonusHelper", 
    "_ItemsBonusHelper", 
    "_OfferBonusHelper", 
    "_PremiumBonusHelper", 
    "_Style3DProgressBonusHelper", 
    "_StyleProgressBonusHelper", 
    "_TankmenBonusHelper", 
    "_TokenBonusHelper", 
    "_TokensBonusHelper", 
    "_VehiclesBonusHelper", 
    "_splitDossierBonus", 
    "absolute_import", 
    "componentConfigAdapter", 
    "copy", 
    "enum", 
    "first", 
    "getBonusType", 
    "splitDossierBonuses", 
    "typing", 
    "viewitems"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getBonusC11Item", 
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusC11Item

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DossierBonus__getAchievementImages", 
    "_DossierBonus__getCommonAwardsVOs", 
    "_DossierBonus__getEpicBonusImages", 
    "_DossierBonus__getItems", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getAchievements", 
    "getAchievementsFromDossier", 
    "getBadges", 
    "getRecords"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getAchievementImages

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getEpicBonusImages

- Kind: method
- Signature: (self, block, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getItems

- Kind: method
- Signature: (self, filterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievementsFromDossier

- Kind: method
- Signature: (self, statsBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.GUI_ITEM_TYPE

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.PREMIUM_ENTITLEMENTS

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBonusType"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._splitDossierBonus

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.componentConfigAdapter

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.getBonusType

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.splitDossierBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.viewitems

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

- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.BonusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType.getTabIdx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.convertExternal (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyExternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyInternalName (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusC11Item (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.formattedList (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getBadges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper.getBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper — INHERITS → comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers — IMPORTS → copy (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers — IMPORTS → enum (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:00Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 67 relationships.
- 2026-12-13T12:15:47Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 67 relationships.
