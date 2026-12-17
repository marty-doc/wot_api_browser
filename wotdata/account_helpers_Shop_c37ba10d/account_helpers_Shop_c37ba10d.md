# account_helpers.Shop runtime API

- Module: account_helpers.Shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:27Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### account_helpers.Shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountCommands", 
    "AmmoIterator", 
    "BUY_VEHICLE_FLAG", 
    "Currency", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "Shop", 
    "SimpleCache", 
    "SoftException", 
    "SyncController", 
    "_CHASSIS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GUN", 
    "_OPTIONALDEVICE", 
    "_RADIO", 
    "_SHELL", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_subtractPrices", 
    "_summPrices", 
    "absolute_import", 
    "ceil", 
    "events", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "items", 
    "pickle", 
    "round_py2_style_int", 
    "tankmen", 
    "vehicles", 
    "viewitems", 
    "zip", 
    "zlib"
  ]
}

### account_helpers.Shop.AmmoIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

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

### account_helpers.Shop.AmmoIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.AmmoIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.BUY_VEHICLE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW", 
    "NONE", 
    "SHELLS"
  ], 
  "bases": []
}

### account_helpers.Shop.Currency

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

### account_helpers.Shop.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Currency", 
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

### account_helpers.Shop.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Currency", 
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

### account_helpers.Shop.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Currency", 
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

### account_helpers.Shop.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Shop.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.Shop.Shop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "_Shop__getCacheRevision", 
    "_Shop__getNextSyncID", 
    "_Shop__getPriceFromCache", 
    "_Shop__getRentPacketsFromCache", 
    "_Shop__getSellPriceModifiersFromCache", 
    "_Shop__getValue", 
    "_Shop__getVehiclePriceFromCache", 
    "_Shop__onGetAmmoSellPriceResponse", 
    "_Shop__onGetComponentPriceResponse", 
    "_Shop__onGetComponentsPriceResponse", 
    "_Shop__onGetItemsResponse", 
    "_Shop__onGetPriceResponse", 
    "_Shop__onGetRentPacketsResponse", 
    "_Shop__onGetSellPriceModifiers", 
    "_Shop__onGetValueResponse", 
    "_Shop__onGetVehiclePriceResponse", 
    "_Shop__onGetVehiclesSellPriceResponse", 
    "_Shop__onSyncComplete", 
    "_Shop__onSyncDataReceived", 
    "_Shop__onSyncResponse", 
    "_Shop__sendSyncRequest", 
    "applyPremiumXPBonus", 
    "buy", 
    "buyAndEquipItem", 
    "buyAndEquipOutfit", 
    "buyAndEquipTankman", 
    "buyBattlePass", 
    "buyBattlePassLevels", 
    "buyBattlePassWithLevels", 
    "buyCustomizations", 
    "buyGoodie", 
    "buyTankman", 
    "buyTokenTankman", 
    "buyVehicle", 
    "getAllItems", 
    "getAmmoSellPrice", 
    "getBerthsPrices", 
    "getCache", 
    "getCacheRevision", 
    "getCamouflageCost", 
    "getChangeRoleCost", 
    "getComponentPrice", 
    "getComponentSellPrice", 
    "getComponentsSellPrice", 
    "getDailyXPFactor", 
    "getDropSkillsCost", 
    "getExchangeRate", 
    "getExchangeRateForShellsAndEqs", 
    "getFreeXPConversion", 
    "getFreeXPToTManXPRate", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "getPaidRemovalCost", 
    "getPlayerEmblemCost", 
    "getPlayerInscriptionCost", 
    "getPremiumCost", 
    "getPrice", 
    "getRentPackets", 
    "getSellPrice", 
    "getSellPriceModifiers", 
    "getSlotsPrices", 
    "getTankmanCost", 
    "getVehiclePrice", 
    "getVehicleSellPrice", 
    "getVehiclesSellPrices", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetC11nItemsNovelty", 
    "resynchronize", 
    "sellCustomizations", 
    "setAccount", 
    "synchronize", 
    "tradeInVehicle", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Shop.Shop._Shop__getCacheRevision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getNextSyncID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getPriceFromCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getRentPacketsFromCache

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getSellPriceModifiersFromCache

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getValue

- Kind: method
- Signature: (self, key, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__getVehiclePriceFromCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCompDescr", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetAmmoSellPriceResponse

- Kind: method
- Signature: (self, resultID, ammo, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "ammo", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetComponentPriceResponse

- Kind: method
- Signature: (self, resultID, compDescr, isSellPrice, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "compDescr", 
      "isSellPrice", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetComponentsPriceResponse

- Kind: method
- Signature: (self, resultID, compDescrs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "compDescrs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetItemsResponse

- Kind: method
- Signature: (self, resultID, itemTypeIdx, nationIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "itemTypeIdx", 
      "nationIdx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetPriceResponse

- Kind: method
- Signature: (self, resultID, typeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "typeCompDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetRentPacketsResponse

- Kind: method
- Signature: (self, resultID, typeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "typeCompDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetSellPriceModifiers

- Kind: method
- Signature: (self, resultID, compDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "compDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetValueResponse

- Kind: method
- Signature: (self, resultID, key, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "key", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetVehiclePriceResponse

- Kind: method
- Signature: (self, resultID, vehCompDescr, isSellPrice, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "vehCompDescr", 
      "isSellPrice", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onGetVehiclesSellPriceResponse

- Kind: method
- Signature: (self, resultID, vehCompDescrs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resultID", 
      "vehCompDescrs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onSyncComplete

- Kind: method
- Signature: (self, syncID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onSyncDataReceived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "resultID", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop._Shop__sendSyncRequest

- Kind: method
- Signature: (self, syncID, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.applyPremiumXPBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buy

- Kind: method
- Signature: (self, itemTypeIdx, nationIdx, itemShopID, count, goldForCredits, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "nationIdx", 
      "itemShopID", 
      "count", 
      "goldForCredits", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyAndEquipItem

- Kind: method
- Signature: (self, vehInvID, compDescr, slotIdx, isPaidRemoval, gunCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "compDescr", 
      "slotIdx", 
      "isPaidRemoval", 
      "gunCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyAndEquipOutfit

- Kind: method
- Signature: (self, vehInvID, outfitData, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "outfitData", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyAndEquipTankman

- Kind: method
- Signature: (self, vehInvID, slot, tmanCostTypeIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "slot", 
      "tmanCostTypeIdx", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyBattlePass

- Kind: method
- Signature: (self, seasonID, chapterID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "seasonID", 
      "chapterID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyBattlePassLevels

- Kind: method
- Signature: (self, seasonID, chapterID, levels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "seasonID", 
      "chapterID", 
      "levels", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyBattlePassWithLevels

- Kind: method
- Signature: (self, seasonID, chapterID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "seasonID", 
      "chapterID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyCustomizations

- Kind: method
- Signature: (self, vehInvID, itemsCount, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "itemsCount", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "goodieID", 
      "count", 
      "forGold", 
      "doActivation", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyTankman

- Kind: method
- Signature: (self, nationIdx, innationIdx, role, tmanCostTypeIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nationIdx", 
      "innationIdx", 
      "role", 
      "tmanCostTypeIdx", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyTokenTankman

- Kind: method
- Signature: (self, nationIdx, innationIdx, role, tokenName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nationIdx", 
      "innationIdx", 
      "role", 
      "tokenName", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.buyVehicle

- Kind: method
- Signature: (self, nationIdx, innationIdx, buyShells, consumablesLayout, recruitCrew, tmanCostTypeIdx, rentPeriod, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "nationIdx", 
      "innationIdx", 
      "buyShells", 
      "consumablesLayout", 
      "recruitCrew", 
      "tmanCostTypeIdx", 
      "rentPeriod", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getAllItems

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getAmmoSellPrice

- Kind: method
- Signature: (self, ammo, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ammo", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getBerthsPrices

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getCache

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getCacheRevision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getCamouflageCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getChangeRoleCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getComponentPrice

- Kind: method
- Signature: (self, compDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getComponentSellPrice

- Kind: method
- Signature: (self, compDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getComponentsSellPrice

- Kind: method
- Signature: (self, compDescrs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compDescrs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getDailyXPFactor

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getDropSkillsCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getExchangeRate

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getExchangeRateForShellsAndEqs

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getFreeXPConversion

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getFreeXPToTManXPRate

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getNextBerthPackPrice

- Kind: method
- Signature: (self, berths, berthsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "berths", 
      "berthsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getNextSlotPrice

- Kind: method
- Signature: (self, slots, slotsPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slots", 
      "slotsPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getPaidRemovalCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getPlayerEmblemCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getPlayerInscriptionCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getPremiumCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getPrice

- Kind: method
- Signature: (self, typeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getRentPackets

- Kind: method
- Signature: (self, typeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getSellPrice

- Kind: method
- Signature: (self, buyPrice, sellPriceModifiers, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "sellPriceModifiers", 
      "itemTypeID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getSellPriceModifiers

- Kind: method
- Signature: (self, compDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getSlotsPrices

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getTankmanCost

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getVehiclePrice

- Kind: method
- Signature: (self, vehCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getVehicleSellPrice

- Kind: method
- Signature: (self, vehCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.getVehiclesSellPrices

- Kind: method
- Signature: (self, vehCompDescrs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehCompDescrs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.isEnabledBuyingGoldEqsForCredits

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.isEnabledBuyingGoldShellsForCredits

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.resetC11nItemsNovelty

- Kind: method
- Signature: (self, itemsList, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemsList", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.resynchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.sellCustomizations

- Kind: method
- Signature: (self, vehInvID, itemCD, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "itemCD", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.synchronize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverCacheRev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.tradeInVehicle

- Kind: method
- Signature: (self, vehInvID, nationIdx, innationIdx, buyShells, consumablesLayout, recruitCrew, tmanCostTypeIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "nationIdx", 
      "innationIdx", 
      "buyShells", 
      "consumablesLayout", 
      "recruitCrew", 
      "tmanCostTypeIdx", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.Shop.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.Shop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Shop.SimpleCache._SimpleCache__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.getAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.getDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.getFileName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.save

- Kind: method
- Signature: (self, descr, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SimpleCache.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SimpleCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/persistent_caches.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### account_helpers.Shop.SyncController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Shop.SyncController._SyncController__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SyncController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "syncID", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SyncController._SyncController__onSyncStreamComplete

- Kind: method
- Signature: (self, syncID, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SyncController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SyncController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SyncController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.SyncController.request

- Kind: method
- Signature: (self, syncID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Shop.SyncController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop._CHASSIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._ENGINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._FUEL_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._OPTIONALDEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._RADIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._TURRET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Shop._subtractPrices

- Kind: function
- Signature: (price1, price2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price1", 
      "price2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop._summPrices

- Kind: function
- Signature: (price1, price2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price1", 
      "price2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Shop.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### account_helpers.Shop.events

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### account_helpers.Shop.getNextBerthPackPrice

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

### account_helpers.Shop.getNextSlotPrice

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

### account_helpers.Shop.round_py2_style_int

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Shop.viewitems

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

### account_helpers.Shop.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.Shop.AmmoIterator — DECLARES_METHOD → account_helpers.Shop.AmmoIterator.next (Runtime class dictionary)
- account_helpers.Shop.AmmoIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.Currency — DECLARES_METHOD → account_helpers.Shop.Currency.convertExternal (Runtime class dictionary)
- account_helpers.Shop.Currency — DECLARES_METHOD → account_helpers.Shop.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.Shop.Currency — DECLARES_METHOD → account_helpers.Shop.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.Shop.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getCacheRevision (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getNextSyncID (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getPriceFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getRentPacketsFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getSellPriceModifiersFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getValue (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__getVehiclePriceFromCache (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetAmmoSellPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetComponentPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetComponentsPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetItemsResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetRentPacketsResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetSellPriceModifiers (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetValueResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetVehiclePriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onGetVehiclesSellPriceResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onSyncComplete (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onSyncDataReceived (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__onSyncResponse (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop._Shop__sendSyncRequest (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.applyPremiumXPBonus (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buy (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyAndEquipItem (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyAndEquipOutfit (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyAndEquipTankman (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyBattlePass (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyBattlePassLevels (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyBattlePassWithLevels (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyCustomizations (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyGoodie (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyTankman (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyTokenTankman (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.buyVehicle (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getAllItems (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getAmmoSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getBerthsPrices (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getCache (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getCacheRevision (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getCamouflageCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getChangeRoleCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getComponentPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getComponentSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getComponentsSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getDailyXPFactor (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getDropSkillsCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getExchangeRate (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getExchangeRateForShellsAndEqs (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getFreeXPConversion (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getFreeXPToTManXPRate (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getNextBerthPackPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getNextSlotPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getPaidRemovalCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getPlayerEmblemCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getPlayerInscriptionCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getPremiumCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getRentPackets (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getSellPriceModifiers (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getSlotsPrices (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getTankmanCost (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getVehiclePrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getVehicleSellPrice (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.getVehiclesSellPrices (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.isEnabledBuyingGoldEqsForCredits (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.isEnabledBuyingGoldShellsForCredits (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.resetC11nItemsNovelty (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.resynchronize (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.sellCustomizations (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.setAccount (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.synchronize (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.tradeInVehicle (Runtime class dictionary)
- account_helpers.Shop.Shop — DECLARES_METHOD → account_helpers.Shop.Shop.waitForSync (Runtime class dictionary)
- account_helpers.Shop.Shop — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.clear (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.get (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.getData (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.save (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — DECLARES_METHOD → account_helpers.Shop.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.Shop.SimpleCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_helpers.Shop.SyncController — DECLARES_METHOD → account_helpers.Shop.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.Shop.SyncController — DECLARES_METHOD → account_helpers.Shop.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.Shop.SyncController — DECLARES_METHOD → account_helpers.Shop.SyncController.destroy (Runtime class dictionary)
- account_helpers.Shop.SyncController — DECLARES_METHOD → account_helpers.Shop.SyncController.request (Runtime class dictionary)
- account_helpers.Shop.SyncController — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Shop.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Shop — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- account_helpers.Shop — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.Shop — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- account_helpers.Shop — IMPORTS → items (Runtime module namespace reference)
- account_helpers.Shop — IMPORTS → items.tankmen (Runtime module namespace reference)
- account_helpers.Shop — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_helpers.Shop — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:27Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 107 relationships.
