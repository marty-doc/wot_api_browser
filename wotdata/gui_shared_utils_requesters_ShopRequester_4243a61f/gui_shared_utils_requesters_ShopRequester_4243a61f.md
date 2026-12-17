# gui.shared.utils.requesters.ShopRequester runtime API

- Module: gui.shared.utils.requesters.ShopRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:42Z
- Symbols: 391
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.ShopRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Currency", 
    "DefaultShopRequester", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GoodieData", 
    "IShopCommonStats", 
    "IShopRequester", 
    "ItemPrice", 
    "ItemsPrices", 
    "MONEY_UNDEFINED", 
    "Money", 
    "ShopCommonStats", 
    "ShopRequester", 
    "WIN_XP_FACTOR_MODE", 
    "_ConditionData", 
    "_DEFAULT_CLAN_CREATION_COST", 
    "_DEFAULT_CRYSTAL_EXCHANGE_RATE", 
    "_DEFAULT_EXCHANGE_RATE", 
    "_DEFAULT_SELL_PRICE_MODIF", 
    "_DEFAULT_SLOT_PRICE", 
    "_NamedGoodieData", 
    "_PREMIUM_CREW_IDX", 
    "_ResourceData", 
    "_TankmenRestoreConfig", 
    "_TargetData", 
    "_VehiclesRestoreConfig", 
    "_logger", 
    "absolute_import", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "getPostProgressionPrice", 
    "getPremiumCost", 
    "getPriceWithDiscount", 
    "iteritems", 
    "logging", 
    "map", 
    "namedtuple", 
    "range", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.shared.utils.requesters.ShopRequester.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.CUSTOM_ROLE_SLOT_CHANGE_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.ShopRequester.Currency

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

### gui.shared.utils.requesters.ShopRequester.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency", 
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

### gui.shared.utils.requesters.ShopRequester.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency", 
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

### gui.shared.utils.requesters.ShopRequester.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency", 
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

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "berthsPrices", 
    "camouflageCost", 
    "changeRoleCost", 
    "clanCreationCost", 
    "clear", 
    "dailyXPFactor", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItemPrice", 
    "getItemsData", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPrices", 
    "getValue", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "revision", 
    "sellPriceModif", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "update", 
    "winXPFactorMode"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
  ]
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.berthsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.camouflageCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.changeRoleCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clanCreationCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dropSkillsCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRateForShellsAndEqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPConversion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPToTManXPRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassLevelCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPricesTuple

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getGoodiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddenBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemPrice

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getNotToBuyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getOperationPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPaidModernizedRemovalCost

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehCamouflagePriceFactor

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehicleRentPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesForGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesSellPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldEqsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldShellsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidDeluxeRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyBasicRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyUpgradedRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerEmblemCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerInscriptionCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.premiumCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.revision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.sellPriceModif

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.slotsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankmanCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.update

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.winXPFactorMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.GOODIE_RESOURCE_TYPE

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

### gui.shared.utils.requesters.ShopRequester.GOODIE_TARGET_TYPE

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

### gui.shared.utils.requesters.ShopRequester.GOODIE_VARIETY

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

### gui.shared.utils.requesters.ShopRequester.GoodieData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieData(variety, target, enabled, lifetime, useby, counter, autostart, condition, resource, expireAfter, roundToEndOfGameDay)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autostart", 
    "condition", 
    "counter", 
    "enabled", 
    "expireAfter", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "useby", 
    "variety"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester.GoodieData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData", 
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

### gui.shared.utils.requesters.ShopRequester.GoodieData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData", 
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

### gui.shared.utils.requesters.ShopRequester.GoodieData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData", 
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

### gui.shared.utils.requesters.ShopRequester.GoodieData.autostart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.condition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.counter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.expireAfter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.lifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.resource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.roundToEndOfGameDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.useby

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.GoodieData.variety

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "berthsPrices", 
    "boosters", 
    "camouflageCost", 
    "changeRoleCost", 
    "crystalExchangeRate", 
    "dailyXPFactor", 
    "demountKits", 
    "discounts", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getAchievementReward", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflageCost", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemCost", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodieByID", 
    "getGoodiesByVariety", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionCost", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItem", 
    "getItemPrice", 
    "getItemsData", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPremiumPacketCost", 
    "getPrices", 
    "getTankmanBerthPrice", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehicleSlotsPrice", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "mentoringLicenses", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "recertificationForms", 
    "revision", 
    "sellPriceModif", 
    "sellPriceModifiers", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "tankmenRestoreConfig", 
    "vehiclesRestoreConfig", 
    "winXPFactorMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.berthsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.boosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.camouflageCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.changeRoleCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.crystalExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.demountKits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.discounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dropSkillsCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRateForShellsAndEqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPConversion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPToTManXPRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getAchievementReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievement", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassLevelCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPricesTuple

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflageCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodieByID

- Kind: method
- Signature: (self, discountID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discountID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesByVariety

- Kind: method
- Signature: (self, variety)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "variety"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddenBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemPrice

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getNotToBuyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getOperationPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPaidModernizedRemovalCost

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPremiumPacketCost

- Kind: method
- Signature: (self, days)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getTankmanBerthPrice

- Kind: method
- Signature: (self, berthsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "berthsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehCamouflagePriceFactor

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleRentPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleSlotsPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesForGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesSellPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldEqsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldShellsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.mentoringLicenses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidDeluxeRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyBasicRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyUpgradedRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerEmblemCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerInscriptionCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.premiumCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.recertificationForms

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.revision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModif

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModifiers

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.slotsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmanCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmenRestoreConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.vehiclesRestoreConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.winXPFactorMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "bestGoody", 
    "customRoleSlotChangeCost", 
    "defaults", 
    "getNotInShopProgressionLvlItems", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "isActionOnPremium", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.bestGoody

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.customRoleSlotChangeCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "isRaw"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getNotInShopProgressionLvlItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPersonalVehicleDiscountPrice

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPetCostWithDiscount

- Kind: method
- Signature: (self, petPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPremiumCostWithDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumPacketDiscounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostItemPrices

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostWithGoodyDiscount

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleDiscountDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleSlotsItemPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.isActionOnPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalPremiumPacketsDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalSlotDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalTankmanDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalVehicleDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.ItemPrice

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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice", 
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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice", 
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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice", 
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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice", 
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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice", 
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

### gui.shared.utils.requesters.ShopRequester.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices._tuplePrice

- Kind: method
- Signature: (priceInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "priceInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getCrystalPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrice

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrices

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getSpecialItemPrices

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyCode"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.hasPriceIn

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.intersect

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "itemToPriceGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.tryGetPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.Money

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

### gui.shared.utils.requesters.ShopRequester.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

### gui.shared.utils.requesters.ShopRequester.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money", 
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

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "_ShopCommonStats__getRestoreConfig", 
    "_getModernizedKey", 
    "berthsPrices", 
    "boosters", 
    "camouflageCost", 
    "changeRoleCost", 
    "clanCreationCost", 
    "crystalExchangeRate", 
    "dailyXPFactor", 
    "demountKits", 
    "discounts", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getAchievementReward", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflageCost", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemCost", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodieByID", 
    "getGoodiesByVariety", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionCost", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItem", 
    "getItemPrice", 
    "getItemsData", 
    "getNotInShopProgressionLvlItems", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPremiumPacketCost", 
    "getPrices", 
    "getTankmanBerthPrice", 
    "getValue", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehicleSlotsPrice", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "mentoringLicenses", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "recertificationForms", 
    "revision", 
    "sellPriceModif", 
    "sellPriceModifiers", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "tankmenRestoreConfig", 
    "vehiclesRestoreConfig", 
    "winXPFactorMode"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats"
  ]
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats._ShopCommonStats__getRestoreConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats._getModernizedKey

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.berthsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.boosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.camouflageCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.changeRoleCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.clanCreationCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.crystalExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.demountKits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.discounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dropSkillsCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRateForShellsAndEqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPConversion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPToTManXPRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getAchievementReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievement", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassLevelCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPricesTuple

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflageCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodieByID

- Kind: method
- Signature: (self, discountID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discountID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesByVariety

- Kind: method
- Signature: (self, variety)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "variety"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddenBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupHiddens

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupPriceFactors

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemPrice

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotInShopProgressionLvlItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotToBuyVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getOperationPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPaidModernizedRemovalCost

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPremiumPacketCost

- Kind: method
- Signature: (self, days)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "days"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getTankmanBerthPrice

- Kind: method
- Signature: (self, berthsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "berthsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehCamouflagePriceFactor

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleRentPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleSlotsPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesForGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesSellPriceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldEqsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldShellsForCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.mentoringLicenses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidDeluxeRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyBasicRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyUpgradedRemovalCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerEmblemCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerInscriptionCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.premiumCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.recertificationForms

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.revision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModif

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModifiers

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.slotsPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmanCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmenRestoreConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.vehiclesRestoreConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.winXPFactorMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ShopRequester__applyGoodyToStudyCost", 
    "_ShopRequester__getDiscountsDescriptionsByTarget", 
    "_ShopRequester__getPriceWithDiscount", 
    "_ShopRequester__personalDiscountsByTarget", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "bestGoody", 
    "clear", 
    "customRoleSlotChangeCost", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getValue", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "getVehicleSlotsPrice", 
    "isActionOnPremium", 
    "personalPetDiscounts", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IShopRequester"
  ]
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__applyGoodyToStudyCost

- Kind: method
- Signature: (self, prices, goody)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prices", 
      "goody"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getPriceWithDiscount

- Kind: method
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "resourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__personalDiscountsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "invData", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.bestGoody

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.customRoleSlotChangeCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "isRaw"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPersonalVehicleDiscountPrice

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPetCostWithDiscount

- Kind: method
- Signature: (self, petPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPremiumCostWithDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumPacketDiscounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostItemPrices

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostWithGoodyDiscount

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleDiscountDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsItemPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.isActionOnPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPetDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPremiumPacketsDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalSlotDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalTankmanDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalVehicleDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

### gui.shared.utils.requesters.ShopRequester.WIN_XP_FACTOR_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALWAYS", 
    "DAILY"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.ShopRequester._ConditionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ConditionData(conditionType, value)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditionType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester._ConditionData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData", 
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

### gui.shared.utils.requesters.ShopRequester._ConditionData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ConditionData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData", 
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

### gui.shared.utils.requesters.ShopRequester._ConditionData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ConditionData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData", 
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

### gui.shared.utils.requesters.ShopRequester._ConditionData.conditionType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

### gui.shared.utils.requesters.ShopRequester._ConditionData.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

### gui.shared.utils.requesters.ShopRequester._DEFAULT_CLAN_CREATION_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.ShopRequester._DEFAULT_CRYSTAL_EXCHANGE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.ShopRequester._DEFAULT_EXCHANGE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.ShopRequester._DEFAULT_SELL_PRICE_MODIF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.utils.requesters.ShopRequester._NamedGoodieData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTargetValue"
  ], 
  "bases": [
    "goodies.goodie_helpers.GoodieData"
  ]
}

### gui.shared.utils.requesters.ShopRequester._NamedGoodieData.getTargetValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._NamedGoodieData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester._PREMIUM_CREW_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.ShopRequester._ResourceData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ResourceData(resourceType, value, isPercentage)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isPercentage", 
    "resourceType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester._ResourceData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData", 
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

### gui.shared.utils.requesters.ShopRequester._ResourceData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ResourceData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData", 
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

### gui.shared.utils.requesters.ShopRequester._ResourceData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ResourceData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData", 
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

### gui.shared.utils.requesters.ShopRequester._ResourceData.isPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

### gui.shared.utils.requesters.ShopRequester._ResourceData.resourceType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

### gui.shared.utils.requesters.ShopRequester._ResourceData.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TankmenRestoreConfig(freeDuration, billableDuration, cost, limit)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "billableDuration", 
    "cost", 
    "freeDuration", 
    "limit"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TankmenRestoreConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TankmenRestoreConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.billableDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.freeDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._TargetData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TargetData(targetType, targetValue, limit)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "limit", 
    "targetType", 
    "targetValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester._TargetData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData", 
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

### gui.shared.utils.requesters.ShopRequester._TargetData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TargetData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData", 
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

### gui.shared.utils.requesters.ShopRequester._TargetData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TargetData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData", 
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

### gui.shared.utils.requesters.ShopRequester._TargetData.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

### gui.shared.utils.requesters.ShopRequester._TargetData.targetType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

### gui.shared.utils.requesters.ShopRequester._TargetData.targetValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VehiclesRestoreConfig(restoreDuration, restoreCooldown, restorePriceModif)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "restoreCooldown", 
    "restoreDuration", 
    "restorePriceModif"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VehiclesRestoreConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VehiclesRestoreConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig", 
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

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restorePriceModif

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

### gui.shared.utils.requesters.ShopRequester._logger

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

### gui.shared.utils.requesters.ShopRequester.getNextBerthPackPrice

- Kind: function
- Signature: (berths, berthsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "berths", 
      "berthsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/item_price.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getNextSlotPrice

- Kind: function
- Signature: (slots, slotsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slots", 
      "slotsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/item_price.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPostProgressionPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "priceTag", 
      "vehType", 
      "priceContainer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/post_progression_prices_common.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPremiumCost

- Kind: function
- Signature: (premiumCosts, goodie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "premiumCosts", 
      "goodie"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.getPriceWithDiscount

- Kind: function
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "resourceData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_helpers.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ShopRequester.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ShopRequester.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ShopRequester.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.utils.requesters.ShopRequester.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ShopRequester.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

### gui.shared.utils.requesters.ShopRequester.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

### gui.shared.utils.requesters.ShopRequester.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

### gui.shared.utils.requesters.ShopRequester.viewitems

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

### gui.shared.utils.requesters.ShopRequester.viewvalues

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

- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Currency.convertExternal (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.update (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clanCreationCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerInscriptionCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester — INHERITS → gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.GoodieData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.GoodieData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.GoodieData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.autostart (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.condition (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.counter (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.enabled (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.expireAfter (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.lifetime (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.resource (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.roundToEndOfGameDay (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.target (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.useby (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.GoodieData.variety (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getAchievementReward (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflageCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodieByID (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesByVariety (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPremiumPacketCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getTankmanBerthPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModifiers (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.crystalExchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.demountKits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.discounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.mentoringLicenses (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerInscriptionCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.recertificationForms (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmenRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.vehiclesRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopCommonStats.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.IShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.IShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ItemPrice.price (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices._tuplePrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.get (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.intersect (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.items (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.override (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.tryGetPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ItemsPrices.update (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money._Money__convert (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money._copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money._setValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.apply (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.exchange (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.get (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getNegative (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getPositive (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getShortage (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.getSignValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.hasMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.isSet (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.items (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.iterallitems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.makeFrom (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.makeMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.replaceAll (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toAbs (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toDictsList (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toNonNegative (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.Money.toSignDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.credits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.currencies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.Money.gold (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats._ShopCommonStats__getRestoreConfig (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats._getModernizedKey (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getAchievementReward (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflageCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodieByID (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesByVariety (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPremiumPacketCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getTankmanBerthPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModifiers (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.clanCreationCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.crystalExchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.demountKits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.discounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.mentoringLicenses (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerInscriptionCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.recertificationForms (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmenRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.vehiclesRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopCommonStats.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats — INHERITS → skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__applyGoodyToStudyCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getPriceWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__personalDiscountsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.ShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPetDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.ShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — INHERITS → gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IShopRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._ConditionData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ConditionData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ConditionData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ConditionData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ConditionData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ConditionData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ConditionData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._ConditionData.conditionType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ConditionData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._ConditionData.value (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ConditionData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._NamedGoodieData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._NamedGoodieData.getTargetValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._NamedGoodieData — INHERITS → goodies.goodie_helpers.GoodieData (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ResourceData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ResourceData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._ResourceData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._ResourceData.isPercentage (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._ResourceData.resourceType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._ResourceData.value (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.billableDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.cost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.freeDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.limit (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TargetData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TargetData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._TargetData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TargetData.limit (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TargetData.targetType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TargetData — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._TargetData.targetValue (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TargetData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreCooldown (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restorePriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.range.count (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ShopRequester.range.index (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.range.start (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.range.step (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ShopRequester.range.stop (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.ShopRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:42Z | runtime_introspection | Read-only REPL inventory: 391 symbols and 377 relationships.
