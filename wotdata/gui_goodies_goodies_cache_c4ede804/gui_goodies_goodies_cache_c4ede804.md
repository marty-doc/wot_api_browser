# gui.goodies.goodies_cache runtime API

- Module: gui.goodies.goodies_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:34Z
- Symbols: 227
- Resources: 0

## Runtime symbols

### gui.goodies.goodies_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Booster", 
    "CURRENCY_TO_RESOURCE_TYPE", 
    "ClanReservePresenter", 
    "DemountKit", 
    "GOODIE_STATE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GoodiesCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "LOG_WARNING", 
    "MentoringLicense", 
    "Money", 
    "PersonalPetDiscount", 
    "PersonalVehicleDiscount", 
    "REQ_CRITERIA", 
    "RecertificationForm", 
    "TYPE_CHECKING", 
    "_DISCOUNT_TYPES_MAPPING", 
    "_GOODIES_VARIETY_MAPPING", 
    "_createBooster", 
    "_createDemountKit", 
    "_createDiscount", 
    "_createMentoringLicense", 
    "_createRecertificationForm", 
    "defaultdict", 
    "dependency"
  ]
}

### gui.goodies.goodies_cache.Booster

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

### gui.goodies.goodies_cache.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Booster", 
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

### gui.goodies.goodies_cache.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Booster"
}

### gui.goodies.goodies_cache.ClanReservePresenter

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

### gui.goodies.goodies_cache.ClanReservePresenter.boosterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.clanReserveType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.effectTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter", 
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

### gui.goodies.goodies_cache.ClanReservePresenter.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.ClanReservePresenter.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.ClanReservePresenter"
}

### gui.goodies.goodies_cache.DemountKit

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

### gui.goodies.goodies_cache.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.DemountKit", 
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

### gui.goodies.goodies_cache.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.DemountKit"
}

### gui.goodies.goodies_cache.GOODIE_STATE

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

### gui.goodies.goodies_cache.GOODIE_TARGET_TYPE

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

### gui.goodies.goodies_cache.GOODIE_VARIETY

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

### gui.goodies.goodies_cache.GoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_GoodiesCache__clearCache", 
    "_GoodiesCache__getGoodieItem", 
    "_GoodiesCache__getGoodies", 
    "_GoodiesCache__makeGoodie", 
    "_items", 
    "clear", 
    "fini", 
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "haveBooster", 
    "init", 
    "isBoosterHiddenInShop", 
    "itemsCache", 
    "personalGoodies"
  ], 
  "bases": [
    "skeletons.gui.goodies.IGoodiesCache"
  ]
}

### gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__clearCache

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__getGoodieItem

- Kind: method
- Signature: (self, itemID, itemShopRef, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemID", 
      "itemShopRef", 
      "currency"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__getGoodies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodies", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__makeGoodie

- Kind: method
- Signature: (self, goodieID, goodieDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "goodieDescription"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache._items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache"
}

### gui.goodies.goodies_cache.GoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseFormID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.GoodiesCache.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.GoodiesCache"
}

### gui.goodies.goodies_cache.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.goodies.goodies_cache.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.IItemsCache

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

### gui.goodies.goodies_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.IItemsCache"
}

### gui.goodies.goodies_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IItemsCache", 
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

### gui.goodies.goodies_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IItemsCache", 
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

### gui.goodies.goodies_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.IItemsCache"
}

### gui.goodies.goodies_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IItemsCache", 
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

### gui.goodies.goodies_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.IItemsCache", 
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

### gui.goodies.goodies_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.IItemsCache"
}

### gui.goodies.goodies_cache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.goodies.goodies_cache.MentoringLicense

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

### gui.goodies.goodies_cache.MentoringLicense.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense", 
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

### gui.goodies.goodies_cache.MentoringLicense.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense", 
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

### gui.goodies.goodies_cache.MentoringLicense.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense", 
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

### gui.goodies.goodies_cache.MentoringLicense.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense", 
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

### gui.goodies.goodies_cache.MentoringLicense.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense", 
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

### gui.goodies.goodies_cache.MentoringLicense.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.MentoringLicense.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.MentoringLicense"
}

### gui.goodies.goodies_cache.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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

### gui.goodies.goodies_cache.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.goodies.goodies_cache.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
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
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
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
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.Money"
}

### gui.goodies.goodies_cache.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.PersonalPetDiscount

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

### gui.goodies.goodies_cache.PersonalPetDiscount.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalPetDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount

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

### gui.goodies.goodies_cache.PersonalVehicleDiscount._PersonalVehicleDiscount__getEffectValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount", 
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

### gui.goodies.goodies_cache.PersonalVehicleDiscount.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount.targetName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.PersonalVehicleDiscount.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.PersonalVehicleDiscount"
}

### gui.goodies.goodies_cache.REQ_CRITERIA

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

### gui.goodies.goodies_cache.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.REQ_CRITERIA", 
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

### gui.goodies.goodies_cache.RecertificationForm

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

### gui.goodies.goodies_cache.RecertificationForm.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm", 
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

### gui.goodies.goodies_cache.RecertificationForm.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm", 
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

### gui.goodies.goodies_cache.RecertificationForm.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm", 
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

### gui.goodies.goodies_cache.RecertificationForm.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm", 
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

### gui.goodies.goodies_cache.RecertificationForm.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm", 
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

### gui.goodies.goodies_cache.RecertificationForm.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.RecertificationForm.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.goodies_cache.RecertificationForm"
}

### gui.goodies.goodies_cache.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.goodies.goodies_cache._createBooster

- Kind: function
- Signature: (boosterID, boosterDescription, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "boosterID", 
      "boosterDescription", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache._createDemountKit

- Kind: function
- Signature: (demountKitID, demountKitDescription, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "demountKitID", 
      "demountKitDescription", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache._createDiscount

- Kind: function
- Signature: (discountID, discountDescription, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "discountID", 
      "discountDescription", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache._createMentoringLicense

- Kind: function
- Signature: (mentoringLicenseID, mentoringLicenseDescription, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "mentoringLicenseID", 
      "mentoringLicenseDescription", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache._createRecertificationForm

- Kind: function
- Signature: (recertificationFormID, recertificationFormDescription, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "recertificationFormID", 
      "recertificationFormDescription", 
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodies_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.goodies_cache.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster._isEnoughMoney (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getBonusDescription (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getBuyPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getDescription (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getExpiryDate (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getIsAttainable (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getQualityIcon (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getSellPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getShopIcon (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.getTypeAsString (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_METHOD → gui.goodies.goodies_cache.Booster.mayPurchase (Runtime class dictionary)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.buyPrices (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.category (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.inCooldown (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isAvailable (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isEventBooster (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isHidden (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isReadyToActivate (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.isReadyToUse (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.kpi (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.quality (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.sellPrices (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — DECLARES_PROPERTY → gui.goodies.goodies_cache.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.goodies.goodies_cache.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_METHOD → gui.goodies.goodies_cache.ClanReservePresenter.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.boosterType (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.category (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.clanReserveType (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.effectTime (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.effectValue (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.finishTime (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.inCooldown (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — DECLARES_PROPERTY → gui.goodies.goodies_cache.ClanReservePresenter.state (Runtime property descriptor)
- gui.goodies.goodies_cache.ClanReservePresenter — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.getIcon (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.getOverlayType (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_METHOD → gui.goodies.goodies_cache.DemountKit.getSellPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.bigIcon (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.demountKitType (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.description (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.icon (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.iconInfo (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.intCD (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.inventoryCount (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.isForSale (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.itemTypeID (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.itemTypeName (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.longDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.nationID (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.shortDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — DECLARES_PROPERTY → gui.goodies.goodies_cache.DemountKit.userName (Runtime property descriptor)
- gui.goodies.goodies_cache.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__clearCache (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__getGoodieItem (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__getGoodies (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache._GoodiesCache__makeGoodie (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.clear (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.fini (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getActiveBoosterTypes (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getActiveResources (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getBooster (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getBoosterPriceData (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getBoosters (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getClanReserves (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.haveBooster (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.init (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.GoodiesCache.isBoosterHiddenInShop (Runtime class dictionary)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_PROPERTY → gui.goodies.goodies_cache.GoodiesCache._items (Runtime property descriptor)
- gui.goodies.goodies_cache.GoodiesCache — DECLARES_PROPERTY → gui.goodies.goodies_cache.GoodiesCache.personalGoodies (Runtime property descriptor)
- gui.goodies.goodies_cache.GoodiesCache — INHERITS → skeletons.gui.goodies.IGoodiesCache (Runtime class __bases__)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.clear (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.fini (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — DECLARES_METHOD → gui.goodies.goodies_cache.IGoodiesCache.init (Runtime class dictionary)
- gui.goodies.goodies_cache.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_METHOD → gui.goodies.goodies_cache.IItemsCache.fini (Runtime class dictionary)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_METHOD → gui.goodies.goodies_cache.IItemsCache.init (Runtime class dictionary)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_METHOD → gui.goodies.goodies_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_METHOD → gui.goodies.goodies_cache.IItemsCache.update (Runtime class dictionary)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_PROPERTY → gui.goodies.goodies_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_PROPERTY → gui.goodies.goodies_cache.IItemsCache.items (Runtime property descriptor)
- gui.goodies.goodies_cache.IItemsCache — DECLARES_PROPERTY → gui.goodies.goodies_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.goodies.goodies_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_METHOD → gui.goodies.goodies_cache.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_METHOD → gui.goodies.goodies_cache.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_METHOD → gui.goodies.goodies_cache.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_METHOD → gui.goodies.goodies_cache.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_METHOD → gui.goodies.goodies_cache.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.description (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.icon (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.intCD (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.isForSale (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.longDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.nationID (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — DECLARES_PROPERTY → gui.goodies.goodies_cache.MentoringLicense.userName (Runtime property descriptor)
- gui.goodies.goodies_cache.MentoringLicense — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money._Money__convert (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money._copy (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money._setValue (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.apply (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.copy (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.exchange (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.extractMoneyDict (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.get (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getCurrency (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getNegative (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getPositive (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getSetCurrencies (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getShortage (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.getSignValue (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.hasMoney (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.isCompound (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.isCurrencyDefined (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.isDefined (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.isSet (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.items (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.iterallitems (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.iteritems (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.makeFrom (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.makeMoney (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.replace (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.replaceAll (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toAbs (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toDict (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toDictsList (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toMoneyTuple (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toNonNegative (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_METHOD → gui.goodies.goodies_cache.Money.toSignDict (Runtime class dictionary)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.bpcoin (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.credits (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.crystal (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.currencies (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.equipCoin (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.eventCoin (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — DECLARES_PROPERTY → gui.goodies.goodies_cache.Money.gold (Runtime property descriptor)
- gui.goodies.goodies_cache.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodies_cache.PersonalPetDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalPetDiscount.description (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalPetDiscount — INHERITS → gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_METHOD → gui.goodies.goodies_cache.PersonalVehicleDiscount._PersonalVehicleDiscount__getEffectValue (Runtime class dictionary)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.bigIcon (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.description (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.effectValue (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.icon (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.targetName (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — DECLARES_PROPERTY → gui.goodies.goodies_cache.PersonalVehicleDiscount.userName (Runtime property descriptor)
- gui.goodies.goodies_cache.PersonalVehicleDiscount — INHERITS → gui.goodies.goodie_items._PersonalDiscount (Runtime class __bases__)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — DECLARES_METHOD → gui.goodies.goodies_cache.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.goodies_cache.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_METHOD → gui.goodies.goodies_cache.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_METHOD → gui.goodies.goodies_cache.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_METHOD → gui.goodies.goodies_cache.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_METHOD → gui.goodies.goodies_cache.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_METHOD → gui.goodies.goodies_cache.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.description (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.icon (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.intCD (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.isForSale (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.longDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.nationID (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — DECLARES_PROPERTY → gui.goodies.goodies_cache.RecertificationForm.userName (Runtime property descriptor)
- gui.goodies.goodies_cache.RecertificationForm — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.goodies_cache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.goodies.goodies_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:34Z | runtime_introspection | Read-only REPL inventory: 227 symbols and 217 relationships.
