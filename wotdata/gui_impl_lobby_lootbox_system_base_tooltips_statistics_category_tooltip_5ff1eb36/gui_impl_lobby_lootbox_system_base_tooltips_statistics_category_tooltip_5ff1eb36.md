# gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip runtime API

- Module: gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:57Z
- Symbols: 331
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "Array", 
    "BlueprintsBonusSubtypes", 
    "Booster", 
    "CREW_BOOK_RARITY", 
    "DemountKit", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "LOOTBOX_RANDOM_NATIONAL_BLUEPRINT", 
    "LootBoxRandomNationalBonus", 
    "MentoringLicense", 
    "R", 
    "RecertificationForm", 
    "StatisticsCategoryTooltipBonusModel", 
    "StatisticsCategoryTooltipView", 
    "StatisticsCategoryTooltipViewModel", 
    "TYPE_CHECKING", 
    "Type", 
    "ViewImpl", 
    "ViewSettings", 
    "_PACK_REWARDS", 
    "_getItemIcons", 
    "_getItemName", 
    "_isCrewBook", 
    "_isDemountKit", 
    "_isDirective", 
    "_isEquipment", 
    "_isOptionalDevice", 
    "_isPersonalReserves", 
    "_iter2DStyles", 
    "_iter3DStyles", 
    "_iterAttachments", 
    "_iterCustomizations", 
    "_iterGoodies", 
    "_iterItems", 
    "_iterRecruits", 
    "_iterStyles", 
    "_iterVehicles", 
    "_logger", 
    "_mergeCustomizations", 
    "_mergeNationalBlueprints", 
    "_pack2DStyles", 
    "_pack3DStyles", 
    "_packAttachments", 
    "_packBlueprints", 
    "_packBountyEquipment", 
    "_packBrochures", 
    "_packConsumables", 
    "_packCrewBooks", 
    "_packCrewMembers", 
    "_packCustomization", 
    "_packDirectives", 
    "_packExperimentalEquipment", 
    "_packGoodies", 
    "_packGuides", 
    "_packImprovedEquipment", 
    "_packItems", 
    "_packPersonalReserves", 
    "_packRations", 
    "_packStandardEquipment", 
    "_packVehicles", 
    "_setVehicleInfoModel", 
    "backport", 
    "blueprintBonusFactory", 
    "dependency", 
    "getItemTypeID", 
    "getRecruitInfo", 
    "getSingleVehicleForCustomization", 
    "logging", 
    "replaceNoneKwargsModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.BlueprintsBonusSubtypes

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.CREW_BOOK_RARITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.GUI_ITEM_TYPE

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LOOTBOX_RANDOM_NATIONAL_BLUEPRINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LootBoxRandomNationalBonus__ICON_NAMES", 
    "_getWrappedBonusList", 
    "getCount", 
    "getIconName", 
    "getName", 
    "getValue", 
    "isCompensation", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTankmanType", 
    "getValue", 
    "getVehicleType", 
    "setCount", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setValue", 
    "tankman", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getTankmanType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_bonus_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_StatisticsCategoryTooltipView__bonusesCategory", 
    "_StatisticsCategoryTooltipView__customization", 
    "_StatisticsCategoryTooltipView__eventName", 
    "_StatisticsCategoryTooltipView__itemsCache", 
    "_StatisticsCategoryTooltipView__lootBoxes", 
    "_StatisticsCategoryTooltipView__setBonuses", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesCategory", 
    "getBonusesType", 
    "getCompensatedCount", 
    "getEventName", 
    "setBonusesCategory", 
    "setCompensatedCount", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getCompensatedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setBonusesCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setCompensatedCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/statistics_category_tooltip_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLEBONUSX5", 
    "BLUEPRINTS", 
    "BOUNTYEQUIPMENT", 
    "BROCHURE", 
    "COMPONENTS", 
    "CONSUMABLES", 
    "CREDITS", 
    "CREWBONUSX3", 
    "CREWBOOK", 
    "CREWMEMBER", 
    "CRYSTAL", 
    "CUSTOMIZATIONS", 
    "DIRECTIVES", 
    "EXPERIMENTALEQUIPMENT", 
    "FREEXP", 
    "GOLD", 
    "GUIDE", 
    "IMPROVEDEQUIPMENT", 
    "LOOTBOX", 
    "MENTORINGLICENSE", 
    "PERSONALRESERVES", 
    "PREMIUMPLUS", 
    "RATIONS", 
    "RECERTIFICATIONFORM", 
    "STANDARDEQUIPMENT", 
    "STYLE", 
    "STYLE3D", 
    "VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._getItemIcons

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._getItemName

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isCrewBook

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isDemountKit

- Kind: function
- Signature: (goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "goodie"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isDirective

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isEquipment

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isOptionalDevice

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._isPersonalReserves

- Kind: function
- Signature: (goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "goodie"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iter2DStyles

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iter3DStyles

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterAttachments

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterCustomizations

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterGoodies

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterItems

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterRecruits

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
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterStyles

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._iterVehicles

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._logger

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._mergeCustomizations

- Kind: function
- Signature: (customizations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizations"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._mergeNationalBlueprints

- Kind: function
- Signature: (blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "blueprints"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._pack2DStyles

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._pack3DStyles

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packAttachments

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBlueprints

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBountyEquipment

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packBrochures

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packConsumables

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCrewBooks

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCrewMembers

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packCustomization

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packDirectives

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packExperimentalEquipment

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packGoodies

- Kind: function
- Signature: (rewards, model, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rewards", 
      "model", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packGuides

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packImprovedEquipment

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packItems

- Kind: function
- Signature: (rewards, model, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rewards", 
      "model", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packPersonalReserves

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packRations

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packStandardEquipment

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._packVehicles

- Kind: function
- Signature: (rewards, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewards", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip._setVehicleInfoModel

- Kind: function
- Signature: (model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/statistics_category_tooltip.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.blueprintBonusFactory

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
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getRecruitInfo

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.getSingleVehicleForCustomization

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

### gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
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

- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.remove (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.buyPrices (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.category (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.inCooldown (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isHidden (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.kpi (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.quality (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.sellPrices (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.demountKitType (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getIconName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isCompensation (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.LootBoxRandomNationalBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.MentoringLicense — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.bigIcon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.description (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.icon (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.iconInfo (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.intCD (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.isForSale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.longDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.nationID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.shortDescription (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm.userName (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.RecertificationForm — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getTankmanType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.setValue (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.tankman (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getCompensatedCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setBonusesCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setCompensatedCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._StatisticsCategoryTooltipView__setBonuses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.StatisticsCategoryTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.Type — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.statistics_category_tooltip — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:57Z | runtime_introspection | Read-only REPL inventory: 331 symbols and 287 relationships.
