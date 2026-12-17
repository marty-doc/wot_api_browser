# gui.goodies.goodie_items runtime API

- Module: gui.goodies.goodie_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:33Z
- Symbols: 457
- Resources: 0

## Runtime symbols

### gui.goodies.goodie_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BOOSTERS_ORDERS", 
    "BOOSTER_QUALITY_NAMES", 
    "BigWorld", 
    "Booster", 
    "BoosterCategory", 
    "BoosterUICommon", 
    "BoostersType", 
    "CONST_CONTAINER", 
    "ClanReservePresenter", 
    "Currency", 
    "DEMOUNT_KIT_NAMES", 
    "DemountKit", 
    "FORT_ORDER_TYPE", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_TEXT_TO_RESOURCE", 
    "GOODIE_TYPE_TO_KPI_NAME_MAP", 
    "GOODIE_VARIETY", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GUI_SETTINGS", 
    "GoodieExpirationData", 
    "GoodieType", 
    "ICONS_SIZES", 
    "IEpicBattleMetaGameController", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ItemPrice", 
    "ItemPrices", 
    "KPI", 
    "MAX_ACTIVATED_BY_CATEGORY", 
    "MAX_ACTIVE_BOOSTERS_COUNT", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "MentoringLicense", 
    "PREMIUM_BOOSTER_IDS", 
    "PersonalPetDiscount", 
    "PersonalVehicleDiscount", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RecertificationForm", 
    "STORE_CONSTANTS", 
    "UNATTAINABLE_BOOSTER_IDS", 
    "_BOOSTER_QUALITY_VALUES", 
    "_BOOSTER_TYPE_NAMES", 
    "_BOOSTER_TYPE_TEXT", 
    "_CLAN_RESERVE_TO_GUI_TYPE", 
    "_GUI_TYPE_TO_CLAN_RESERVE", 
    "_Goodie", 
    "_PersonalDiscount", 
    "_ms", 
    "backport", 
    "dependency", 
    "first", 
    "getActionPrc", 
    "getBoosterGuiType", 
    "getFullNameForBoosterIcon", 
    "nations", 
    "partial", 
    "replaceHyphenToUnderscore", 
    "text_styles", 
    "time", 
    "time_utils", 
    "typing", 
    "weakref"
  ]
}

### gui.goodies.goodie_items.BOOSTER_QUALITY_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.goodies.goodie_items.Booster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### gui.goodies.goodie_items.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.Booster"
}

### gui.goodies.goodie_items.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.goodies.goodie_items.BoosterUICommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bigIcon", 
    "bigTooltipIcon", 
    "boosterGuiType", 
    "boosterID", 
    "boosterType", 
    "category", 
    "description", 
    "getCooldownAsPercent", 
    "getEffectTimeStr", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIsAttainable", 
    "getIsPremium", 
    "getUsageLeftTime", 
    "getUsageLeftTimeStr", 
    "icon", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.goodie_items.BoosterUICommon.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.bigTooltipIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.boosterGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.boosterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.boosterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.getCooldownAsPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getEffectTimeStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hoursOnly"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.BoosterUICommon.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.BoosterUICommon.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.BoosterUICommon"
}

### gui.goodies.goodie_items.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ClanReservePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "boosterType", 
    "category", 
    "clanReserveType", 
    "effectTime", 
    "effectValue", 
    "finishTime", 
    "getFormattedValue", 
    "inCooldown", 
    "state"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### gui.goodies.goodie_items.ClanReservePresenter.boosterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.clanReserveType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.effectTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ClanReservePresenter.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.ClanReservePresenter.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ClanReservePresenter"
}

### gui.goodies.goodie_items.Currency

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

### gui.goodies.goodie_items.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Currency", 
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

### gui.goodies.goodie_items.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Currency", 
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

### gui.goodies.goodie_items.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.Currency", 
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

### gui.goodies.goodie_items.DemountKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.goodie_items.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.DemountKit"
}

### gui.goodies.goodie_items.FORT_ORDER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATED", 
    "ADDITIONAL_BRIEFING", 
    "ADDITIONAL_BRIEFING_2_0", 
    "ALL", 
    "ARTILLERY", 
    "BOMBER", 
    "COMBAT_PAYMENTS", 
    "COMBAT_PAYMENTS_2_0", 
    "COMPATIBLES", 
    "CONSUMABLES", 
    "EVACUATION", 
    "EVACUATION_EXPIRE", 
    "HEAVY_TRANSPORT", 
    "HEAVY_TRANSPORT_2_0", 
    "MILITARY_EXERCISES", 
    "MILITARY_EXERCISES_2_0", 
    "REQUISITION", 
    "REQUISITION_2_0", 
    "REQUISITION_EXPIRE", 
    "SPECIAL_MISSION", 
    "TACTICAL_TRAINING", 
    "TACTICAL_TRAINING_2_0", 
    "_EXPIRATION_TO_SOURCE", 
    "isOrderCompatible", 
    "isOrderPermanent"
  ], 
  "bases": []
}

### gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderCompatible

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderPermanent

- Kind: method
- Signature: (orderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.FORT_ORDER_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "orderID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.GOODIE_RESOURCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

### gui.goodies.goodie_items.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### gui.goodies.goodie_items.GOODIE_TARGET_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EPIC_POST_BATTLE", 
    "ON_BUY_GOLD_TANKMEN", 
    "ON_BUY_PET", 
    "ON_BUY_PREMIUM", 
    "ON_BUY_SLOT", 
    "ON_BUY_VEHICLE", 
    "ON_DEMOUNT_OPTIONAL_DEVICE", 
    "ON_DROP_SKILL", 
    "ON_EPIC_META", 
    "ON_POST_BATTLE", 
    "XP_TRANSFER"
  ], 
  "bases": []
}

### gui.goodies.goodie_items.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "errCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.GUI_ITEM_TYPE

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

### gui.goodies.goodie_items.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.goodies.goodie_items.GoodieExpirationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieExpirationData(booster, timestamp, amount)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "booster", 
    "timestamp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.goodies.goodie_items.GoodieExpirationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData", 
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

### gui.goodies.goodie_items.GoodieExpirationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieExpirationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData", 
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

### gui.goodies.goodie_items.GoodieExpirationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieExpirationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData", 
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

### gui.goodies.goodie_items.GoodieExpirationData.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

### gui.goodies.goodie_items.GoodieExpirationData.booster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

### gui.goodies.goodie_items.GoodieExpirationData.timestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.GoodieExpirationData"
}

### gui.goodies.goodie_items.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController"
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

### gui.goodies.goodie_items.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrice"
}

### gui.goodies.goodie_items.ItemPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemPrices__itemAltPrice", 
    "_ItemPrices__itemPrice", 
    "_priceValueGenerator", 
    "getMaxValuesAsMoney", 
    "getMinItemPriceByCurrency", 
    "getSum", 
    "hasAltPrice", 
    "hasPriceIn", 
    "itemAltPrice", 
    "itemPrice", 
    "iteritems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.ItemPrices._priceValueGenerator

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.getMaxValuesAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.getMinItemPriceByCurrency

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.getSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.hasAltPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.hasPriceIn

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.ItemPrices.itemAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

### gui.goodies.goodie_items.ItemPrices.itemPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.ItemPrices"
}

### gui.goodies.goodie_items.ItemPrices.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.ItemPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "directOrder"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.KPI"
}

### gui.goodies.goodie_items.MAX_ACTIVE_BOOSTERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.goodies.goodie_items.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.goodies.goodie_items.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.goodie_items.MentoringLicense.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MentoringLicense", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MentoringLicense", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MentoringLicense", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MentoringLicense", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.MentoringLicense", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.MentoringLicense.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.MentoringLicense.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.MentoringLicense"
}

### gui.goodies.goodie_items.PersonalPetDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "description"
  ], 
  "bases": [
    "gui.goodies.goodie_items._PersonalDiscount"
  ]
}

### gui.goodies.goodie_items.PersonalPetDiscount.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalPetDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PersonalVehicleDiscount__getEffectValue", 
    "bigIcon", 
    "description", 
    "effectValue", 
    "icon", 
    "targetName", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._PersonalDiscount"
  ]
}

### gui.goodies.goodie_items.PersonalVehicleDiscount._PersonalVehicleDiscount__getEffectValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.targetName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.PersonalVehicleDiscount.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.PersonalVehicleDiscount"
}

### gui.goodies.goodie_items.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RES_ICONS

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

### gui.goodies.goodie_items.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RES_ICONS", 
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

### gui.goodies.goodie_items.RecertificationForm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.goodie_items.RecertificationForm.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RecertificationForm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RecertificationForm.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RecertificationForm", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RecertificationForm.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RecertificationForm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RecertificationForm.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RecertificationForm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RecertificationForm.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items.RecertificationForm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.RecertificationForm.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.RecertificationForm.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items.RecertificationForm"
}

### gui.goodies.goodie_items.STORE_CONSTANTS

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

### gui.goodies.goodie_items._Goodie

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_Goodie__getDescrAttribute", 
    "_Goodie__getStateAttribute", 
    "bigIcon", 
    "count", 
    "description", 
    "effectTime", 
    "effectValue", 
    "enabled", 
    "expirations", 
    "expireAfter", 
    "finishTime", 
    "getAmountExpiringBy", 
    "getExpiringAmount", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getTimeLeftToNextExpiry", 
    "goodieID", 
    "icon", 
    "isExpirable", 
    "isInAccount", 
    "maxCount", 
    "nextExpiryTime", 
    "state", 
    "useby", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items._Goodie._Goodie__getDescrAttribute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attributeName", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie._Goodie__getStateAttribute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attributeName", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.effectTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.expirations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.expireAfter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.getAmountExpiringBy

- Kind: method
- Signature: (self, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.getExpiringAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.getTimeLeftToNextExpiry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._Goodie.goodieID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.isExpirable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.isInAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.maxCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.nextExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.useby

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._Goodie.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._Goodie"
}

### gui.goodies.goodie_items._PersonalDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "discountID", 
    "getFormattedValue", 
    "limit", 
    "targetName", 
    "targetType", 
    "targetValue"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.goodie_items._PersonalDiscount.discountID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

### gui.goodies.goodie_items._PersonalDiscount.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount", 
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
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items._PersonalDiscount.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

### gui.goodies.goodie_items._PersonalDiscount.targetName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

### gui.goodies.goodie_items._PersonalDiscount.targetType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

### gui.goodies.goodie_items._PersonalDiscount.targetValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodie_items._PersonalDiscount"
}

### gui.goodies.goodie_items._ms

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

### gui.goodies.goodie_items.first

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

### gui.goodies.goodie_items.getActionPrc

- Kind: function
- Signature: (price, defaultPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "defaultPrice"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/economics.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.getBoosterGuiType

- Kind: function
- Signature: (boosterType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "boosterType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.getFullNameForBoosterIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "boosterType", 
      "isPremium", 
      "isExpirable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodie_items.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.goodies.goodie_items.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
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

- gui.goodies.goodie_items.BOOSTER_QUALITY_NAMES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getCooldownAsPercent (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getEffectTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getIsAttainable (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getIsPremium (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTime (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_METHOD → gui.goodies.goodie_items.BoosterUICommon.getUsageLeftTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.bigTooltipIcon (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.boosterGuiType (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.boosterID (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.boosterType (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.category (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.description (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.icon (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — DECLARES_PROPERTY → gui.goodies.goodie_items.BoosterUICommon.userName (Runtime property descriptor)
- gui.goodies.goodie_items.BoosterUICommon — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster._isEnoughMoney (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getBonusDescription (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getBuyPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getDescription (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getExpiryDate (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getIsAttainable (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getQualityIcon (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getShopIcon (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.getTypeAsString (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_METHOD → gui.goodies.goodie_items.Booster.mayPurchase (Runtime class dictionary)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.buyPrices (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.category (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.inCooldown (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isAvailable (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isEventBooster (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isHidden (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isReadyToActivate (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.isReadyToUse (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.kpi (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.quality (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.sellPrices (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — DECLARES_PROPERTY → gui.goodies.goodie_items.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodie_items.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — DECLARES_METHOD → gui.goodies.goodie_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.goodies.goodie_items.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_METHOD → gui.goodies.goodie_items.ClanReservePresenter.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.boosterType (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.category (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.clanReserveType (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.effectTime (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.finishTime (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.inCooldown (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodie_items.ClanReservePresenter.state (Runtime property descriptor)
- gui.goodies.goodie_items.ClanReservePresenter — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodie_items.Currency — DECLARES_METHOD → gui.goodies.goodie_items.Currency.convertExternal (Runtime class dictionary)
- gui.goodies.goodie_items.Currency — DECLARES_METHOD → gui.goodies.goodie_items.Currency.currencyExternalName (Runtime class dictionary)
- gui.goodies.goodie_items.Currency — DECLARES_METHOD → gui.goodies.goodie_items.Currency.currencyInternalName (Runtime class dictionary)
- gui.goodies.goodie_items.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.getIcon (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_METHOD → gui.goodies.goodie_items.DemountKit.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.demountKitType (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.description (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.icon (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — DECLARES_PROPERTY → gui.goodies.goodie_items.DemountKit.userName (Runtime property descriptor)
- gui.goodies.goodie_items.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.FORT_ORDER_TYPE — DECLARES_METHOD → gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderCompatible (Runtime class dictionary)
- gui.goodies.goodie_items.FORT_ORDER_TYPE — DECLARES_METHOD → gui.goodies.goodie_items.FORT_ORDER_TYPE.isOrderPermanent (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.goodies.goodie_items.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_METHOD → gui.goodies.goodie_items.GoodieExpirationData._asdict (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_METHOD → gui.goodies.goodie_items.GoodieExpirationData._make (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_METHOD → gui.goodies.goodie_items.GoodieExpirationData._replace (Runtime class dictionary)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_PROPERTY → gui.goodies.goodie_items.GoodieExpirationData.amount (Runtime property descriptor)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_PROPERTY → gui.goodies.goodie_items.GoodieExpirationData.booster (Runtime property descriptor)
- gui.goodies.goodie_items.GoodieExpirationData — DECLARES_PROPERTY → gui.goodies.goodie_items.GoodieExpirationData.timestamp (Runtime property descriptor)
- gui.goodies.goodie_items.GoodieExpirationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.goodies.goodie_items.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_METHOD → gui.goodies.goodie_items.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.goodies.goodie_items.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.goodies.goodie_items.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.getSum (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrices.iteritems (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrices — DECLARES_PROPERTY → gui.goodies.goodie_items.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrices — DECLARES_PROPERTY → gui.goodies.goodie_items.ItemPrices.itemPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.ItemPrice — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrice.getCurrency (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice — DECLARES_METHOD → gui.goodies.goodie_items.ItemPrice.isDefined (Runtime class dictionary)
- gui.goodies.goodie_items.ItemPrice — DECLARES_PROPERTY → gui.goodies.goodie_items.ItemPrice.defPrice (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrice — DECLARES_PROPERTY → gui.goodies.goodie_items.ItemPrice.price (Runtime property descriptor)
- gui.goodies.goodie_items.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.KPI — DECLARES_METHOD → gui.goodies.goodie_items.KPI.getDescriptionR (Runtime class dictionary)
- gui.goodies.goodie_items.KPI — DECLARES_METHOD → gui.goodies.goodie_items.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.isDebuff (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.isPositive (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.name (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.situational (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.specValue (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.type (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.value (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — DECLARES_PROPERTY → gui.goodies.goodie_items.KPI.vehicleTypes (Runtime property descriptor)
- gui.goodies.goodie_items.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.browser_customtitle (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.classesShort (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.contextmenu (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.datetime_months (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.datetime_months_full (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.datetime_months_short (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.denunciation (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.header_level (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.header_vehicletype (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.internetProviderName (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.internetProviderTariff (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.levels (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.levels_roman (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.loading_battletypes (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.nations (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.tank_params (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — DECLARES_METHOD → gui.goodies.goodie_items.MENU.tankmen (Runtime class dictionary)
- gui.goodies.goodie_items.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_METHOD → gui.goodies.goodie_items.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_METHOD → gui.goodies.goodie_items.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_METHOD → gui.goodies.goodie_items.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_METHOD → gui.goodies.goodie_items.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_METHOD → gui.goodies.goodie_items.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.description (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.icon (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodie_items.MentoringLicense.userName (Runtime property descriptor)
- gui.goodies.goodie_items.MentoringLicense — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.PersonalPetDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalPetDiscount.description (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalPetDiscount — INHERITS → gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_METHOD → gui.goodies.goodie_items.PersonalVehicleDiscount._PersonalVehicleDiscount__getEffectValue (Runtime class dictionary)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.description (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.icon (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.targetName (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items.PersonalVehicleDiscount.userName (Runtime property descriptor)
- gui.goodies.goodie_items.PersonalVehicleDiscount — INHERITS → gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodie_items.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.goodie_items.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — DECLARES_METHOD → gui.goodies.goodie_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.goodies.goodie_items.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_METHOD → gui.goodies.goodie_items.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_METHOD → gui.goodies.goodie_items.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_METHOD → gui.goodies.goodie_items.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_METHOD → gui.goodies.goodie_items.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_METHOD → gui.goodies.goodie_items.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.description (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.icon (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.intCD (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.isForSale (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.longDescription (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.nationID (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodie_items.RecertificationForm.userName (Runtime property descriptor)
- gui.goodies.goodie_items.RecertificationForm — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie._Goodie__getDescrAttribute (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie._Goodie__getStateAttribute (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie.getAmountExpiringBy (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie.getExpiringAmount (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_METHOD → gui.goodies.goodie_items._Goodie.getTimeLeftToNextExpiry (Runtime class dictionary)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.bigIcon (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.count (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.description (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.effectTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.effectValue (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.enabled (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.expirations (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.expireAfter (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.finishTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.goodieID (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.icon (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.isExpirable (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.isInAccount (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.maxCount (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.nextExpiryTime (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.state (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.useby (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — DECLARES_PROPERTY → gui.goodies.goodie_items._Goodie.userName (Runtime property descriptor)
- gui.goodies.goodie_items._Goodie — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_METHOD → gui.goodies.goodie_items._PersonalDiscount.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items._PersonalDiscount.discountID (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items._PersonalDiscount.limit (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items._PersonalDiscount.targetName (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items._PersonalDiscount.targetType (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount — DECLARES_PROPERTY → gui.goodies.goodie_items._PersonalDiscount.targetValue (Runtime property descriptor)
- gui.goodies.goodie_items._PersonalDiscount — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodie_items.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodie_items — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.goodies.goodie_items — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → nations (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → time (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → typing (Runtime module namespace reference)
- gui.goodies.goodie_items — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:33Z | runtime_introspection | Read-only REPL inventory: 457 symbols and 454 relationships.
