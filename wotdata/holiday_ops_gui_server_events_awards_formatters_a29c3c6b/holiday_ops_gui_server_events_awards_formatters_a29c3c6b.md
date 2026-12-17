# holiday_ops.gui.server_events.awards_formatters runtime API

- Module: holiday_ops.gui.server_events.awards_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:04Z
- Symbols: 245
- Resources: 0

## Runtime symbols

### holiday_ops.gui.server_events.awards_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "BlueprintBonusFormatter", 
    "BlueprintHOBonusFormatter", 
    "CrewBooksEpicBonusFormatter", 
    "CrewBooksGiftMachineEpicBonusFormatter", 
    "CurrenciesBonusFormatter", 
    "Currency", 
    "CustomizationsNYBonusFormatter", 
    "EPIC_AWARD_SIZE", 
    "GoodiesBonusFormatter", 
    "GoodiesGiftMachineEpicBonusFormatter", 
    "HOCoinBonusFormatter", 
    "HOCurrenciesBonusFormatter", 
    "HOLootBoxBonusFormatter", 
    "HORandomResourceBonusFormatter", 
    "HORentVehiclesBonusFormatter", 
    "HO_RANDOM_RESOURCE", 
    "ItemsBonusFormatter", 
    "ItemsGiftMachineEpicBonusFormatter", 
    "LABEL_ALIGN", 
    "LARGE_AWARD_SIZE", 
    "MEDIUM_AWARD_SIZE", 
    "PREMIUM_ENTITLEMENTS", 
    "PreformattedBonus", 
    "PremiumDaysEpicBonusFormatter", 
    "PremiumDaysGiftMachineEpicBonusFormatter", 
    "PremiumDaysHOEpicBonusFormatter", 
    "QUESTS", 
    "R", 
    "RES_ICONS", 
    "RentVehiclesBonusFormatter", 
    "SimpleBonusFormatter", 
    "SimpleGiftMachineEpicBonusFormatter", 
    "TEXT_FORMATTERS", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusFormatter", 
    "TokenBonusFormatter", 
    "absolute_import", 
    "backport", 
    "formatCountLabel", 
    "getCoinID", 
    "getDefaultFormattersMap", 
    "getHOGiftAwardsPacker", 
    "getHOGiftFormatterMap", 
    "i18n", 
    "text_styles"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.AWARDS_SIZES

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

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getIcons", 
    "_getLabel", 
    "_getLabelAlign"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getIcons

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabelAlign

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getIcons", 
    "_getLabel", 
    "_getLabelAlign"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.BlueprintBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getIcons

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabelAlign

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImages", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getUserName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.Currency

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

### holiday_ops.gui.server_events.awards_formatters.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency", 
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

### holiday_ops.gui.server_events.awards_formatters.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency", 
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

### holiday_ops.gui.server_events.awards_formatters.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.Currency", 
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

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImage", 
    "_makePostprocessTags"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._getImage

- Kind: method
- Signature: (cls, c11nItem, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "c11nItem", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._makePostprocessTags

- Kind: method
- Signature: (self, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "c11nItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.EPIC_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getBoosters", 
    "_getDemountKitImages", 
    "_getImages", 
    "_getImagesRecertificationForm", 
    "_getMentoringLicenses", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getBoosters

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getDemountKitImages

- Kind: method
- Signature: (cls, demountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "demountKit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImages

- Kind: method
- Signature: (cls, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImagesRecertificationForm

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getMentoringLicenses

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getUserName

- Kind: method
- Signature: (cls, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDemountKitImages", 
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.GoodiesBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getDemountKitImages

- Kind: method
- Signature: (cls, demountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "demountKit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getLabelFormatter", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getLabelFormatter

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getUserName

- Kind: method
- Signature: (cls, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "styleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_format", 
    "_getLabelFormatter"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CurrenciesBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._getLabelFormatter

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getLabelFormatter", 
    "_getUserName"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getLabelFormatter

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getUserName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.RentVehiclesBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.HO_RANDOM_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter.getTooltip

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_formatBonusLabel", 
    "_getImages", 
    "_getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.LABEL_ALIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CENTER", 
    "RIGHT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.LARGE_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.awards_formatters.MEDIUM_AWARD_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.server_events.awards_formatters.PREMIUM_ENTITLEMENTS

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

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getFormattedLabel", 
    "getHighlightIcon", 
    "getHighlightType", 
    "getImage", 
    "getOverlayIcon", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters._PreformattedBonus"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getFormattedLabel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightType

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayType

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getUserName"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter._getUserName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1726, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleTypeName", 
      "keyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_formatRent", 
    "_getRentArgs", 
    "_getRentImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._formatRent

- Kind: method
- Signature: (self, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentArgs

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentImages

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_getCompensationReason", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getLabel", 
    "_getLabelAlign", 
    "_getLabelFormatter", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "_isCompensation"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getCompensationReason

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelAlign

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelFormatter

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getUserName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._isCompensation

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TmanTemplateBonusFormatter__formatTmanTemplateToken", 
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._TmanTemplateBonusFormatter__formatTmanTemplateToken

- Kind: method
- Signature: (self, tokenID, _, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "_", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lootBox", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBox"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.formatCountLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "count", 
      "defaultStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.getCoinID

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
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.getDefaultFormattersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.getHOGiftAwardsPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.server_events.awards_formatters.getHOGiftFormatterMap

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/awards_formatters.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.server_events.awards_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.AwardsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getIcons (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter._getLabelAlign (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getIcons (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter._getLabelAlign (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.BlueprintHOBonusFormatter — INHERITS → gui.server_events.awards_formatters.BlueprintBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.CrewBooksBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CrewBooksGiftMachineEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.CrewBooksEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CurrenciesBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.Currency — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.Currency.convertExternal (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.Currency.currencyExternalName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.Currency.currencyInternalName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._getImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter._makePostprocessTags (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.CustomizationsNYBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getDemountKitImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.GoodiesGiftMachineEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.GoodiesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCoinBonusFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter — INHERITS → gui.server_events.awards_formatters.CurrenciesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter._getFormattedBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HOLootBoxBonusFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORandomResourceBonusFormatter — INHERITS → holiday_ops.gui.server_events.awards_formatters.HOCurrenciesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.HORentVehiclesBonusFormatter — INHERITS → gui.server_events.awards_formatters.RentVehiclesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getItems (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.ItemsGiftMachineEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.LABEL_ALIGN — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PreformattedBonus — INHERITS → gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysGiftMachineEpicBonusFormatter — INHERITS → holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.PremiumDaysHOEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.PremiumDaysEpicBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.QUESTS.getActionDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.QUESTS.getBonusName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getResource (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._formatRent (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentArgs (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter._getRentImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.RentVehiclesBonusFormatter — INHERITS → gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getCompensationReason (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getHighlightType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelAlign (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getLabelFormatter (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getOverlayType (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter._isCompensation (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleBonusFormatter — INHERITS → gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter._getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.SimpleGiftMachineEpicBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._TmanTemplateBonusFormatter__formatTmanTemplateToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TmanTemplateBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- holiday_ops.gui.server_events.awards_formatters.TokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- holiday_ops.gui.server_events.awards_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.server_events.awards_formatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- holiday_ops.gui.server_events.awards_formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:04Z | runtime_introspection | Read-only REPL inventory: 245 symbols and 236 relationships.
