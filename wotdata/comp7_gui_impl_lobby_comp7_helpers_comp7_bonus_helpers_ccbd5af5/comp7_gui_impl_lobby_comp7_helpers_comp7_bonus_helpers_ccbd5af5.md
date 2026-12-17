# comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:54Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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
  "attribute_count": 15, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.C11nProgressTokenBonus", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.ComponentViewType", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.Currency", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusC11Item

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper.getBonusType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.CustomizationsBonusHelper", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "block", 
      "record", 
      "iconSize", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getEpicBonusImages

- Kind: method
- Signature: (self, block, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "block", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._DossierBonus__getItems

- Kind: method
- Signature: (self, filterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getAchievementsFromDossier

- Kind: method
- Signature: (self, statsBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statsBlock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus.getRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.GUI_ITEM_TYPE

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.PREMIUM_ENTITLEMENTS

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
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._BaseBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CreditsBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrewBooksBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._CrystalBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DogTagBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._DossierBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._EquipCoinBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._GoodiesBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._ItemsBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._OfferBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._PremiumBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._Style3DProgressBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._StyleProgressBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TankmenBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokenBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._TokensBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._VehiclesBonusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers._splitDossierBonus

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_bonus_helpers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.getBonusType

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.splitDossierBonuses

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_bonus_helpers.viewitems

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

- 2026-12-17T11:56:54Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 67 relationships.
