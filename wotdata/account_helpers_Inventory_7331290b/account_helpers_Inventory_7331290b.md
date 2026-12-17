# account_helpers.Inventory runtime API

- Module: account_helpers.Inventory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:14Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### account_helpers.Inventory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AbilitiesHelper", 
    "AccountCommands", 
    "Event", 
    "Inventory", 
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
    "_logger", 
    "absolute_import", 
    "array", 
    "chain", 
    "collections", 
    "getAmmoAsDict", 
    "items", 
    "logging", 
    "partial", 
    "range", 
    "synchronizeDicts", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### account_helpers.Inventory.AbilitiesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "abilitiesManager", 
    "addPerks", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetPerks", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.AbilitiesHelper.abilitiesManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.addPerks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "battle", 
      "vehicleID", 
      "scopeIndex", 
      "perksList", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/abilities.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/abilities.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/abilities.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.AbilitiesHelper.resetPerks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battle", 
      "vehicleID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/abilities.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.AbilitiesHelper.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/abilities.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "_Inventory__changeTankmanRoleOnShopSynced", 
    "_Inventory__destroyModernizedOptDev", 
    "_Inventory__dropSkillsTmanOnShopSynced", 
    "_Inventory__easyTankEquipApplyOnShopSynced", 
    "_Inventory__equipOptDevsSequenceOnShopSynced", 
    "_Inventory__equipOptionDeviceOnShopSynced", 
    "_Inventory__freeXPToTankmanOnShopSynced", 
    "_Inventory__onGetCacheResponse", 
    "_Inventory__onGetItemsResponse", 
    "_Inventory__replacePassportOnShopSynced", 
    "_Inventory__respecTmanOnShopSynced", 
    "_Inventory__sellItemOnShopSynced", 
    "_Inventory__sellMultipleItemsOnShopSynced", 
    "_Inventory__sellVehicleOnShopSynced", 
    "_Inventory__setAndFillLayoutsOnShopSynced", 
    "_Inventory__setEquipmentSlotTypeOnShopSynched", 
    "_Inventory__upgradeOptDevOnShopSynced", 
    "addAllUniqueTankmen", 
    "addCrewSkin", 
    "addCustomizationItem", 
    "addExpiringGoodie", 
    "addGoodie", 
    "addMentoringLicense", 
    "addTankmanExperience", 
    "addTankmanSkill", 
    "addTankmanSkills", 
    "changeTankmanRole", 
    "changeVehicleSetting", 
    "changeVehicleSetupGroup", 
    "claimRewardForPostProgression", 
    "convertJunkTankmen", 
    "destroyModernizedOptDev", 
    "discardPostProgressionPairs", 
    "dismissTankman", 
    "dropTankmanSkills", 
    "earnAllSkillsForVehicleCrew", 
    "easyTankEquipApply", 
    "emptyBarracks", 
    "equip", 
    "equipCrewSkin", 
    "equipEquipments", 
    "equipOptDevsSequence", 
    "equipOptionalDevice", 
    "equipShells", 
    "equipTankman", 
    "equipTurret", 
    "fillAllTankmenSkills", 
    "freeXPToTankman", 
    "getCache", 
    "getCallbackProxy", 
    "getItems", 
    "giveAllTankmenMaxXp", 
    "obtainAll", 
    "obtainVehicle", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "purchasePostProgressionPair", 
    "purchasePostProgressionSteps", 
    "repair", 
    "replacePassport", 
    "resetAllTankmenSkills", 
    "respecTankman", 
    "returnCrew", 
    "sell", 
    "sellMultiple", 
    "sellVehicle", 
    "setAccount", 
    "setAndFillLayouts", 
    "setEquipmentSlotType", 
    "switchNation", 
    "switchPrebattleAmmoPanelAvailability", 
    "synchronize", 
    "transferTankmenXp", 
    "unequipCrewSkin", 
    "upgradeOptDev", 
    "useCrewBook"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.Inventory._Inventory__changeTankmanRoleOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, roleIdx, vehTypeCompDescr, groupID, groupSize, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "roleIdx", 
      "vehTypeCompDescr", 
      "groupID", 
      "groupSize", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__destroyModernizedOptDev

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "deviceCompDescr", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__dropSkillsTmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "dropSkillsCostIdx", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__easyTankEquipApplyOnShopSynced

- Kind: method
- Signature: (self, easyTankEquipData, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "easyTankEquipData", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__equipOptDevsSequenceOnShopSynced

- Kind: method
- Signature: (self, vehInvID, devices, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "devices", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__equipOptionDeviceOnShopSynced

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "deviceCompDescr", 
      "slotIdx", 
      "isAllSetups", 
      "isPaidRemoval", 
      "callback", 
      "useDemountKit", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__freeXPToTankmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "freeXP", 
      "groupID", 
      "groupSize", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__onGetItemsResponse

- Kind: method
- Signature: (self, itemTypeIdx, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__replacePassportOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "isPremium", 
      "isFemale", 
      "fnGroupID", 
      "firstNameID", 
      "lnGroupID", 
      "lastNameID", 
      "iGroupID", 
      "iconID", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__respecTmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "vehicleIntCD", 
      "tmanCostTypeIdx", 
      "groupID", 
      "groupSize", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__sellItemOnShopSynced

- Kind: method
- Signature: (self, itemTypeIdx, itemInvID, count, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "itemInvID", 
      "count", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__sellMultipleItemsOnShopSynced

- Kind: method
- Signature: (self, itemList, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "itemList", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__sellVehicleOnShopSynced

- Kind: method
- Signature: (self, vehiclesSellData, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehiclesSellData", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__setAndFillLayoutsOnShopSynced

- Kind: method
- Signature: (self, vehInvID, shellsLayout, equipmentType, eqsLayout, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "shellsLayout", 
      "equipmentType", 
      "eqsLayout", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__setEquipmentSlotTypeOnShopSynched

- Kind: method
- Signature: (self, vehInvID, slotID, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "slotID", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory._Inventory__upgradeOptDevOnShopSynced

- Kind: method
- Signature: (self, optDevID, vehInvID, setupIdx, slotIdx, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "optDevID", 
      "vehInvID", 
      "setupIdx", 
      "slotIdx", 
      "callback", 
      "resultID", 
      "shopRev"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addAllUniqueTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addCrewSkin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skinsDict", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addCustomizationItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "custType", 
      "itemID", 
      "amount", 
      "vehTypeCD", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addExpiringGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "goodieID", 
      "amount", 
      "expirePeriod", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodieID", 
      "amount", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nLicences", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addTankmanExperience

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "xp", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addTankmanSkill

- Kind: method
- Signature: (self, tmanInvID, utilizationType, skillName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "utilizationType", 
      "skillName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.addTankmanSkills

- Kind: method
- Signature: (self, tmanInvID, utilizationType, skillNames, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "utilizationType", 
      "skillNames", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.changeTankmanRole

- Kind: method
- Signature: (self, tmanInvID, roleIdx, vehTypeCompDescr, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "roleIdx", 
      "vehTypeCompDescr", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.changeVehicleSetting

- Kind: method
- Signature: (self, vehInvID, setting, isOn, source, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "setting", 
      "isOn", 
      "source", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.changeVehicleSetupGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "groupID", 
      "layoutIdx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.claimRewardForPostProgression

- Kind: method
- Signature: (self, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.convertJunkTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.destroyModernizedOptDev

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "deviceCompDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.discardPostProgressionPairs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "stepIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.dismissTankman

- Kind: method
- Signature: (self, tmanInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.dropTankmanSkills

- Kind: method
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "dropSkillsCostIdx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.earnAllSkillsForVehicleCrew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.easyTankEquipApply

- Kind: method
- Signature: (self, easyTankEquipData, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "easyTankEquipData", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.emptyBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equip

- Kind: method
- Signature: (self, vehInvID, itemCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "itemCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipCrewSkin

- Kind: method
- Signature: (self, tmanInvID, skinID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "skinID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipEquipments

- Kind: method
- Signature: (self, vehInvID, eqs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "eqs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipOptDevsSequence

- Kind: method
- Signature: (self, vehInvID, devices, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "devices", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipOptionalDevice

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "deviceCompDescr", 
      "slotIdx", 
      "isAllSetups", 
      "isPaidRemoval", 
      "callback", 
      "useDemountKit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipShells

- Kind: method
- Signature: (self, vehInvID, shells, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "shells", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipTankman

- Kind: method
- Signature: (self, vehInvID, slot, tmanInvID, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "slot", 
      "tmanInvID", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.equipTurret

- Kind: method
- Signature: (self, vehInvID, turretCompDescr, gunCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "turretCompDescr", 
      "gunCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.fillAllTankmenSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fillInBarracks", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.freeXPToTankman

- Kind: method
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "freeXP", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.getCache

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.getCallbackProxy

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.getItems

- Kind: method
- Signature: (self, itemTypeIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.giveAllTankmenMaxXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.obtainAll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.obtainVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.purchasePostProgressionPair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "stepID", 
      "pairType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.purchasePostProgressionSteps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "stepIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.repair

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.replacePassport

- Kind: method
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "isPremium", 
      "isFemale", 
      "fnGroupID", 
      "firstNameID", 
      "lnGroupID", 
      "lastNameID", 
      "iGroupID", 
      "iconID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.resetAllTankmenSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.respecTankman

- Kind: method
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "vehicleIntCD", 
      "tmanCostTypeIdx", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.returnCrew

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.sell

- Kind: method
- Signature: (self, itemTypeIdx, itemInvID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "itemInvID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.sellMultiple

- Kind: method
- Signature: (self, itemList, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemList", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.sellVehicle

- Kind: method
- Signature: (self, vehiclesSellData, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesSellData", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.setAndFillLayouts

- Kind: method
- Signature: (self, vehInvID, shellsLayout, eqsLayout, equipmentType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "shellsLayout", 
      "eqsLayout", 
      "equipmentType", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.setEquipmentSlotType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "slotID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.switchNation

- Kind: method
- Signature: (self, itemName, nextItemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemName", 
      "nextItemName", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.switchPrebattleAmmoPanelAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "groupID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.transferTankmenXp

- Kind: method
- Signature: (self, sourceTmanID, targetTmanID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sourceTmanID", 
      "targetTmanID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.unequipCrewSkin

- Kind: method
- Signature: (self, tmanInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.upgradeOptDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optDevID", 
      "vehInvID", 
      "setupIdx", 
      "slotIdx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.Inventory.useCrewBook

- Kind: method
- Signature: (self, crewBookCD, crewBookCount, vehInvID, tmanInvID, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "crewBookCD", 
      "crewBookCount", 
      "vehInvID", 
      "tmanInvID", 
      "groupID", 
      "groupSize", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory._CHASSIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._ENGINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._EQUIPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._FUEL_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._OPTIONALDEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._RADIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._TURRET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.Inventory._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### account_helpers.Inventory.array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item


Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Inventory.getAmmoAsDict

- Kind: function
- Signature: (ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ammo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/Inventory.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.partial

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

### account_helpers.Inventory.range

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

### account_helpers.Inventory.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.range", 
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

### account_helpers.Inventory.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.range", 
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

### account_helpers.Inventory.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.range", 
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

### account_helpers.Inventory.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.Inventory.viewitems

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

### account_helpers.Inventory.viewvalues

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

- account_helpers.Inventory.AbilitiesHelper — DECLARES_METHOD → account_helpers.Inventory.AbilitiesHelper.addPerks (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper — DECLARES_METHOD → account_helpers.Inventory.AbilitiesHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper — DECLARES_METHOD → account_helpers.Inventory.AbilitiesHelper.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper — DECLARES_METHOD → account_helpers.Inventory.AbilitiesHelper.resetPerks (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper — DECLARES_METHOD → account_helpers.Inventory.AbilitiesHelper.setAccount (Runtime class dictionary)
- account_helpers.Inventory.AbilitiesHelper — DECLARES_PROPERTY → account_helpers.Inventory.AbilitiesHelper.abilitiesManager (Runtime property descriptor)
- account_helpers.Inventory.AbilitiesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__changeTankmanRoleOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__destroyModernizedOptDev (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__dropSkillsTmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__easyTankEquipApplyOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__equipOptDevsSequenceOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__equipOptionDeviceOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__freeXPToTankmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__onGetCacheResponse (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__onGetItemsResponse (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__replacePassportOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__respecTmanOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__sellItemOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__sellMultipleItemsOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__sellVehicleOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__setAndFillLayoutsOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__setEquipmentSlotTypeOnShopSynched (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory._Inventory__upgradeOptDevOnShopSynced (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addAllUniqueTankmen (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addCustomizationItem (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addExpiringGoodie (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addGoodie (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addMentoringLicense (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addTankmanExperience (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addTankmanSkill (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.addTankmanSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.changeTankmanRole (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.changeVehicleSetting (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.changeVehicleSetupGroup (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.claimRewardForPostProgression (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.convertJunkTankmen (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.destroyModernizedOptDev (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.discardPostProgressionPairs (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.dismissTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.dropTankmanSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.earnAllSkillsForVehicleCrew (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.easyTankEquipApply (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.emptyBarracks (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equip (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipEquipments (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipOptDevsSequence (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipOptionalDevice (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipShells (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.equipTurret (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.fillAllTankmenSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.freeXPToTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.getCache (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.getCallbackProxy (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.getItems (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.giveAllTankmenMaxXp (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.obtainAll (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.obtainVehicle (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.purchasePostProgressionPair (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.purchasePostProgressionSteps (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.repair (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.replacePassport (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.resetAllTankmenSkills (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.respecTankman (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.returnCrew (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.sell (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.sellMultiple (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.sellVehicle (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.setAccount (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.setAndFillLayouts (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.setEquipmentSlotType (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.switchNation (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.switchPrebattleAmmoPanelAvailability (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.synchronize (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.transferTankmenXp (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.unequipCrewSkin (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.upgradeOptDev (Runtime class dictionary)
- account_helpers.Inventory.Inventory — DECLARES_METHOD → account_helpers.Inventory.Inventory.useCrewBook (Runtime class dictionary)
- account_helpers.Inventory.Inventory — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.array — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.Inventory.range — DECLARES_METHOD → account_helpers.Inventory.range._newrange__getitem_slice (Runtime class dictionary)
- account_helpers.Inventory.range — DECLARES_METHOD → account_helpers.Inventory.range.count (Runtime class dictionary)
- account_helpers.Inventory.range — DECLARES_METHOD → account_helpers.Inventory.range.index (Runtime class dictionary)
- account_helpers.Inventory.range — DECLARES_PROPERTY → account_helpers.Inventory.range.start (Runtime property descriptor)
- account_helpers.Inventory.range — DECLARES_PROPERTY → account_helpers.Inventory.range.step (Runtime property descriptor)
- account_helpers.Inventory.range — DECLARES_PROPERTY → account_helpers.Inventory.range.stop (Runtime property descriptor)
- account_helpers.Inventory.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- account_helpers.Inventory — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.Inventory — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → Event (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → collections (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → items (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → items.tankmen (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.Inventory — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:14Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 103 relationships.
