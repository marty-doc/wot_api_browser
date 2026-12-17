# account_helpers.offers.offer_bonuses runtime API

- Module: account_helpers.offers.offer_bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:16Z
- Symbols: 410
- Resources: 0

## Runtime symbols

### account_helpers.offers.offer_bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "BATTLE_BONUS_X5_TOKEN", 
    "BlueprintTypes", 
    "BoosterOfferBonus", 
    "CREW_BONUS_X3_TOKEN", 
    "CountableIntegralBonus", 
    "CountableIntegralOfferBonus", 
    "CreditsBonus", 
    "CreditsOfferBonus", 
    "CrewBooksBonus", 
    "CrewBooksOfferBonus", 
    "CrewSkinsBonus", 
    "CrewSkinsBonusFactory", 
    "CrewSkinsOfferBonus", 
    "CrewSkinsOfferBonusFactory", 
    "CrystalBonus", 
    "CrystalOfferBonus", 
    "Currency", 
    "CustomizationsBonus", 
    "CustomizationsOfferBonus", 
    "DemountKitOfferBonus", 
    "EXTRA_PARAMS_JOINER", 
    "FreeXpBonus", 
    "FreeXpOfferBonus", 
    "GUI_ITEM_TYPE", 
    "GoldBonus", 
    "GoldOfferBonus", 
    "GoodiesBonus", 
    "GoodiesOfferBonus", 
    "ICustomizationService", 
    "IntelligenceBlueprintBonus", 
    "IntelligenceBlueprintOfferBonus", 
    "ItemsBonus", 
    "ItemsBonusFactory", 
    "ItemsOfferBonus", 
    "ItemsOfferBonusFactory", 
    "NationalBlueprintBonus", 
    "NationalBlueprintOfferBonus", 
    "OFFER_BONUSES", 
    "OfferBonusAdapter", 
    "OfferBonusMixin", 
    "OfferEconomyBonusMixin", 
    "OfferItemsBonusMixin", 
    "PREMIUM_ENTITLEMENTS", 
    "PlusPremiumDaysBonus", 
    "PlusPremiumDaysOfferBonus", 
    "R", 
    "RES_SHOP", 
    "SLOT_HIGHLIGHT_TYPES", 
    "STORE_CONSTANTS", 
    "TankmenBonus", 
    "TankmenOfferBonus", 
    "TankwomanBonus", 
    "TankwomanOfferBonus", 
    "TokensBonus", 
    "TokensOfferBonus", 
    "VEHICLE_CUSTOMIZATION", 
    "VehicleBlueprintBonus", 
    "VehicleBlueprintOfferBonus", 
    "VehiclesBonus", 
    "VehiclesOfferBonus", 
    "X3CrewTokensBonus", 
    "X3CrewTokensOfferBonus", 
    "X5BattleTokensBonus", 
    "X5BattleTokensOfferBonus", 
    "_ET", 
    "_canCustomizationBeAdded", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "blueprintsOfferBonusFactory", 
    "dependency", 
    "getFragmentType", 
    "getItemExtraParams", 
    "getStorageItemDescr", 
    "getTypeUserName", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "goodiesOfferBonusFactory", 
    "int2roman", 
    "itemgetter", 
    "localizedFullName", 
    "stripHTMLTags", 
    "tagText", 
    "tokensOfferFactory", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### account_helpers.offers.offer_bonuses.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### account_helpers.offers.offer_bonuses.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### account_helpers.offers.offer_bonuses.BoosterOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "displayedItem", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.GoodiesOfferBonus"
  ]
}

### account_helpers.offers.offer_bonuses.BoosterOfferBonus.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.BoosterOfferBonus"
}

### account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.BoosterOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.BoosterOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.BoosterOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### account_helpers.offers.offer_bonuses.CountableIntegralBonus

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

### account_helpers.offers.offer_bonuses.CountableIntegralBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralBonus", 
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

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.CountableIntegralBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### account_helpers.offers.offer_bonuses.CreditsBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CreditsBonus", 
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
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CreditsOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DESCRIPTION_NAME"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.CreditsBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### account_helpers.offers.offer_bonuses.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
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
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksBonus", 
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
    "first_line": 3495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItems", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferNationalFlag"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin", 
    "gui.server_events.bonuses.CrewBooksBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CrewBooksOfferBonus._getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferNationalFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewBooksOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CrewSkinsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "compensation", 
    "format", 
    "formattedList", 
    "getItems"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus._CrewSkinsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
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
    "first_line": 3421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.compensation

- Kind: method
- Signature: (self, compensatedNumber, customCompensation, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compensatedNumber", 
      "customCompensation", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CREW_SKINS_BONUS_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "displayedBonusData", 
    "displayedItem", 
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferHighlight", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.CrewSkinsBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus"
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus"
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrewSkinsOfferBonusFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CREW_SKINS_BONUS_CLASS"
  ], 
  "bases": [
    "gui.server_events.bonuses.CrewSkinsBonusFactory"
  ]
}

### account_helpers.offers.offer_bonuses.CrystalBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getWrappedEpicBonusList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CrystalBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrystalBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrystalBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrystalBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrystalBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CrystalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CrystalOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "ICON_NAME"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.CrystalBonus"
  ]
}

### account_helpers.offers.offer_bonuses.Currency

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

### account_helpers.offers.offer_bonuses.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.Currency", 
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

### account_helpers.offers.offer_bonuses.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.Currency", 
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

### account_helpers.offers.offer_bonuses.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.Currency", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus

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

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsBonus", 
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

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "displayedItem", 
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferHighlight", 
    "getOfferIcon", 
    "getOfferName", 
    "isMaxCountExceeded"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.CustomizationsBonus"
  ]
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus"
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.isMaxCountExceeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.CustomizationsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "displayedItem", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.GoodiesOfferBonus"
  ]
}

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus"
}

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.DemountKitOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.EXTRA_PARAMS_JOINER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.offers.offer_bonuses.FreeXpBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getIconLabel", 
    "getList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### account_helpers.offers.offer_bonuses.FreeXpBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.FreeXpBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.FreeXpBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.FreeXpBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.FreeXpOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DESCRIPTION_NAME"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.FreeXpBonus"
  ]
}

### account_helpers.offers.offer_bonuses.GUI_ITEM_TYPE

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

### account_helpers.offers.offer_bonuses.GoldBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### account_helpers.offers.offer_bonuses.GoldBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoldBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoldBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoldBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoldOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "formatValue"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.GoldBonus"
  ]
}

### account_helpers.offers.offer_bonuses.GoldOfferBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoldOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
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
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus._getGoodies

- Kind: method
- Signature: (self, goodieGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getDemountKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getMentoringLicenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getRecertificationForms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesBonus", 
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
    "first_line": 1965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getGiftCount", 
    "getOfferHighlight"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.GoodiesBonus"
  ]
}

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getOfferHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.GoodiesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ICustomizationService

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

### account_helpers.offers.offer_bonuses.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

### account_helpers.offers.offer_bonuses.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService"
}

### account_helpers.offers.offer_bonuses.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ICustomizationService", 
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

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "displayedBonusData", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.IntelligenceBlueprintBonus"
  ]
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus"
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### account_helpers.offers.offer_bonuses.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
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
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsBonus", 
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
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsBonusFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CREW_BOOKS_BONUS_CLASS", 
    "ITEMS_BONUS_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.ItemsOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItems", 
    "getOfferDescription"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin", 
    "gui.server_events.bonuses.ItemsBonus"
  ]
}

### account_helpers.offers.offer_bonuses.ItemsOfferBonus._getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.ItemsOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CREW_BOOKS_BONUS_CLASS", 
    "ITEMS_BONUS_CLASS"
  ], 
  "bases": [
    "gui.server_events.bonuses.ItemsBonusFactory"
  ]
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "displayedBonusData", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.NationalBlueprintBonus"
  ]
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus"
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CAN_BE_SHOWN"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin"
  ]
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CAN_BE_SHOWN", 
    "canBeShown", 
    "displayedBonusData", 
    "displayedItem", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferDescription", 
    "getOfferHighlight", 
    "getOfferIcon", 
    "getOfferName", 
    "getOfferNationalFlag", 
    "isMaxCountExceeded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.canBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin"
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferNationalFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferBonusMixin.isMaxCountExceeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "ICON_NAME", 
    "_getCurrencyResource", 
    "getGiftCount", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin"
  ]
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin._getCurrencyResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItems", 
    "displayedBonusData", 
    "displayedItem", 
    "getGiftCount"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin"
  ]
}

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin._getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin"
}

### account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.OfferItemsBonusMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.PREMIUM_ENTITLEMENTS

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

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses._PremiumDaysBonus"
  ]
}

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus", 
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
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESCRIPTION_NAME", 
    "getOfferIcon"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin", 
    "gui.server_events.bonuses.PlusPremiumDaysBonus"
  ]
}

### account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4030, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM

### account_helpers.offers.offer_bonuses.RES_SHOP.getArtefactIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.getBoosterIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.getModuleIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.getNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.getShellIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.getStyleIcon

- Kind: method
- Signature: (cls, size, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 7999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.hasShellIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.hasStyleIcon

- Kind: method
- Signature: (cls, size, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.RES_SHOP.hasVehicleIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.RES_SHOP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_SHOP.py", 
    "first_line": 8064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.SLOT_HIGHLIGHT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.TankmenBonus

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

### account_helpers.offers.offer_bonuses.TankmenBonus._makeTmanInfoByDescr

- Kind: method
- Signature: (cls, td)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenDataForCrew

- Kind: method
- Signature: (cls, vehCD, roleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenBonus", 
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

### account_helpers.offers.offer_bonuses.TankmenOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.TankmenBonus"
  ]
}

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankmenOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TankwomanBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "formatValue"
  ], 
  "bases": [
    "gui.server_events.bonuses.TankmenBonus"
  ]
}

### account_helpers.offers.offer_bonuses.TankwomanBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TankwomanBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TankwomanOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TankmenOfferBonus", 
    "gui.server_events.bonuses.TankwomanBonus"
  ]
}

### account_helpers.offers.offer_bonuses.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### account_helpers.offers.offer_bonuses.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TokensOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferIcon"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11458, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "elementType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEHICLE_CUSTOMIZATION.py", 
    "first_line": 11545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_VehicleBlueprintBonus__getVehicleName", 
    "_format", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getFragmentCD", 
    "_getWrappedBonusList", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getCount", 
    "getIconResource", 
    "getImage", 
    "getImageCategory", 
    "getLabel", 
    "getTooltip", 
    "getWrappedLootBoxesBonusList"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFragmentCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "big"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "displayedBonusData", 
    "getOfferDescription", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus"
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehiclesBonus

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

### account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesBonus", 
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

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "c11n", 
    "displayedBonusData", 
    "displayedItem", 
    "displayedVehicleInfo", 
    "getInventoryCount", 
    "getOfferName", 
    "getOfferNationalFlag", 
    "isMaxCountExceeded", 
    "isWithCrew"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.VehiclesBonus"
  ]
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedVehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferNationalFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isMaxCountExceeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isWithCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.offer_bonuses.VehiclesOfferBonus"
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
    "gui.server_events.bonuses.X3CrewTokensBonus"
  ]
}

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleSubset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getOfferDescription", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.TokensOfferBonus", 
    "gui.server_events.bonuses.X5BattleTokensBonus"
  ]
}

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses._ET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### account_helpers.offers.offer_bonuses._canCustomizationBeAdded

- Kind: function
- Signature: (c11nItem, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "c11nItem", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.offers.offer_bonuses.blueprintsOfferBonusFactory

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
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getItemExtraParams

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_helpers.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getStorageItemDescr

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_helpers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getTypeUserName

- Kind: function
- Signature: (vehType, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehType", 
      "isElite"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.getVehicleCDForNational

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.goodiesOfferBonusFactory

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
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.int2roman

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

### account_helpers.offers.offer_bonuses.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.offer_bonuses.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewSkin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.stripHTMLTags

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.tagText

- Kind: function
- Signature: (text, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "text", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/formatters.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.tokensOfferFactory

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
      "isCompensation", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.offer_bonuses.viewitems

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

### account_helpers.offers.offer_bonuses.viewvalues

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

- account_helpers.offers.offer_bonuses.BoosterOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.BoosterOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.BoosterOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.BoosterOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.GoodiesOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CountableIntegralBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CountableIntegralOfferBonus — INHERITS → gui.server_events.bonuses.CountableIntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CreditsBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CreditsOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CreditsOfferBonus — INHERITS → gui.server_events.bonuses.CreditsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksOfferBonus._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewBooksOfferBonus.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewBooksOfferBonus — INHERITS → gui.server_events.bonuses.CrewBooksBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsBonusFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus._CrewSkinsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonusFactory — INHERITS → gui.server_events.bonuses.CrewSkinsBonusFactory (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrewSkinsOfferBonus — INHERITS → gui.server_events.bonuses.CrewSkinsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrystalBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrystalBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrystalBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrystalBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrystalBonus.getWrappedEpicBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CrystalBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CrystalBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrystalOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CrystalOfferBonus — INHERITS → gui.server_events.bonuses.CrystalBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.Currency — DECLARES_METHOD → account_helpers.offers.offer_bonuses.Currency.convertExternal (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency — DECLARES_METHOD → account_helpers.offers.offer_bonuses.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency — DECLARES_METHOD → account_helpers.offers.offer_bonuses.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.CustomizationsOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.CustomizationsOfferBonus — INHERITS → gui.server_events.bonuses.CustomizationsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.DemountKitOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.DemountKitOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.DemountKitOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.GoodiesOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.FreeXpBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.FreeXpBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.FreeXpBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.FreeXpBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.FreeXpOfferBonus — INHERITS → gui.server_events.bonuses.FreeXpBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoldBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoldBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoldBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoldBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoldOfferBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoldOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoldOfferBonus — INHERITS → gui.server_events.bonuses.GoldBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus._getGoodies (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getBoosters (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getDemountKits (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getDiscounts (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.GoodiesOfferBonus.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.GoodiesOfferBonus — INHERITS → gui.server_events.bonuses.GoodiesBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.buyItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.closeCustomization (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.createCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.destroyCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.fini (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getAnchorParams (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCamouflages (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getHightlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getItemByCD (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getItemByID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getPaints (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getSelectionMode (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getStyles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.highlightRegions (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.init (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.isRegionSelected (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.resetHighlighting (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.selectRegions (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.sellItem (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.setDOFenabled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.setDOFparams (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.showCustomization (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.startHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.stopHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.ICustomizationService.isOver3dScene (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.ICustomizationService — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.IntelligenceBlueprintOfferBonus — INHERITS → gui.server_events.bonuses.IntelligenceBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsBonusFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.hasIconFormat (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonusFactory — INHERITS → gui.server_events.bonuses.ItemsBonusFactory (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsOfferBonus._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.ItemsOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.ItemsOfferBonus — INHERITS → gui.server_events.bonuses.ItemsBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.NationalBlueprintOfferBonus — INHERITS → gui.server_events.bonuses.NationalBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferBonusAdapter — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.canBeShown (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferHighlight (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferBonusMixin.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.OfferBonusMixin.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferBonusMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin._getCurrencyResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin._getItems (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin — DECLARES_METHOD → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.getGiftCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.OfferItemsBonusMixin.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.OfferItemsBonusMixin — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.getList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysBonus — INHERITS → gui.server_events.bonuses._PremiumDaysBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferEconomyBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.PlusPremiumDaysOfferBonus — INHERITS → gui.server_events.bonuses.PlusPremiumDaysBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getModuleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getShellIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.getStyleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.hasShellIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — DECLARES_METHOD → account_helpers.offers.offer_bonuses.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.RES_SHOP — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.SLOT_HIGHLIGHT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenData (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankmenOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankmenOfferBonus — INHERITS → gui.server_events.bonuses.TankmenBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TankwomanBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TankwomanBonus — INHERITS → gui.server_events.bonuses.TankmenBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.TankmenOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TankwomanOfferBonus — INHERITS → gui.server_events.bonuses.TankwomanBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensBonus.getTokens (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.TokensOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.TokensOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.TokensOfferBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getFragmentCD (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._getWrapperType (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus._isFinalFragment (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.canPacked (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImage (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getImageCategory (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getTooltip (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehicleBlueprintOfferBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.compensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentBattles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentCycle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentDays (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentInfo (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentSeason (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getRentWins (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getVehicles (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getInventoryCount (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.getOfferNationalFlag (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isMaxCountExceeded (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedBonusData (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedItem (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.displayedVehicleInfo (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — DECLARES_PROPERTY → account_helpers.offers.offer_bonuses.VehiclesOfferBonus.isWithCrew (Runtime property descriptor)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.VehiclesOfferBonus — INHERITS → gui.server_events.bonuses.VehiclesBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconBySize (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getUserName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.TokensOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X3CrewTokensOfferBonus — INHERITS → gui.server_events.bonuses.X3CrewTokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus._format (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconBySize (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getIconResource (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getUserName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferDescription (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus — DECLARES_METHOD → account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus.getOfferName (Runtime class dictionary)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.TokensOfferBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.X5BattleTokensOfferBonus — INHERITS → gui.server_events.bonuses.X5BattleTokensBonus (Runtime class __bases__)
- account_helpers.offers.offer_bonuses.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.offer_bonuses — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- account_helpers.offers.offer_bonuses — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- account_helpers.offers.offer_bonuses — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.offer_bonuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:16Z | runtime_introspection | Read-only REPL inventory: 410 symbols and 410 relationships.
