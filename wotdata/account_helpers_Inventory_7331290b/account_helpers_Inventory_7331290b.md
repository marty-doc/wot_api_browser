# account_helpers.Inventory runtime API

- Module: account_helpers.Inventory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:06Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### account_helpers.Inventory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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
  "attribute_count": 11, 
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
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.resetPerks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.AbilitiesHelper.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.AbilitiesHelper"
}

### account_helpers.Inventory.Inventory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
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
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__destroyModernizedOptDev

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__dropSkillsTmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__easyTankEquipApplyOnShopSynced

- Kind: method
- Signature: (self, easyTankEquipData, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__equipOptDevsSequenceOnShopSynced

- Kind: method
- Signature: (self, vehInvID, devices, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__equipOptionDeviceOnShopSynced

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__freeXPToTankmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__onGetItemsResponse

- Kind: method
- Signature: (self, itemTypeIdx, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__replacePassportOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__respecTmanOnShopSynced

- Kind: method
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__sellItemOnShopSynced

- Kind: method
- Signature: (self, itemTypeIdx, itemInvID, count, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__sellMultipleItemsOnShopSynced

- Kind: method
- Signature: (self, itemList, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__sellVehicleOnShopSynced

- Kind: method
- Signature: (self, vehiclesSellData, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__setAndFillLayoutsOnShopSynced

- Kind: method
- Signature: (self, vehInvID, shellsLayout, equipmentType, eqsLayout, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__setEquipmentSlotTypeOnShopSynched

- Kind: method
- Signature: (self, vehInvID, slotID, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory._Inventory__upgradeOptDevOnShopSynced

- Kind: method
- Signature: (self, optDevID, vehInvID, setupIdx, slotIdx, callback, resultID, shopRev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addAllUniqueTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addCrewSkin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addCustomizationItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addExpiringGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addTankmanExperience

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addTankmanSkill

- Kind: method
- Signature: (self, tmanInvID, utilizationType, skillName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.addTankmanSkills

- Kind: method
- Signature: (self, tmanInvID, utilizationType, skillNames, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.changeTankmanRole

- Kind: method
- Signature: (self, tmanInvID, roleIdx, vehTypeCompDescr, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.changeVehicleSetting

- Kind: method
- Signature: (self, vehInvID, setting, isOn, source, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.changeVehicleSetupGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.claimRewardForPostProgression

- Kind: method
- Signature: (self, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.convertJunkTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.destroyModernizedOptDev

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.discardPostProgressionPairs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.dismissTankman

- Kind: method
- Signature: (self, tmanInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.dropTankmanSkills

- Kind: method
- Signature: (self, tmanInvID, dropSkillsCostIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.earnAllSkillsForVehicleCrew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.easyTankEquipApply

- Kind: method
- Signature: (self, easyTankEquipData, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.emptyBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equip

- Kind: method
- Signature: (self, vehInvID, itemCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipCrewSkin

- Kind: method
- Signature: (self, tmanInvID, skinID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipEquipments

- Kind: method
- Signature: (self, vehInvID, eqs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipOptDevsSequence

- Kind: method
- Signature: (self, vehInvID, devices, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipOptionalDevice

- Kind: method
- Signature: (self, vehInvID, deviceCompDescr, slotIdx, isAllSetups, isPaidRemoval, callback, useDemountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipShells

- Kind: method
- Signature: (self, vehInvID, shells, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipTankman

- Kind: method
- Signature: (self, vehInvID, slot, tmanInvID, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.equipTurret

- Kind: method
- Signature: (self, vehInvID, turretCompDescr, gunCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.fillAllTankmenSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.freeXPToTankman

- Kind: method
- Signature: (self, tmanInvID, freeXP, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.getCache

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.getCallbackProxy

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.getItems

- Kind: method
- Signature: (self, itemTypeIdx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.giveAllTankmenMaxXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.obtainAll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.obtainVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.purchasePostProgressionPair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.purchasePostProgressionSteps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.repair

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.replacePassport

- Kind: method
- Signature: (self, tmanInvID, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.resetAllTankmenSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.respecTankman

- Kind: method
- Signature: (self, tmanInvID, vehicleIntCD, tmanCostTypeIdx, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.returnCrew

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.sell

- Kind: method
- Signature: (self, itemTypeIdx, itemInvID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.sellMultiple

- Kind: method
- Signature: (self, itemList, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.sellVehicle

- Kind: method
- Signature: (self, vehiclesSellData, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.setAndFillLayouts

- Kind: method
- Signature: (self, vehInvID, shellsLayout, eqsLayout, equipmentType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.setEquipmentSlotType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.switchNation

- Kind: method
- Signature: (self, itemName, nextItemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.switchPrebattleAmmoPanelAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.transferTankmenXp

- Kind: method
- Signature: (self, sourceTmanID, targetTmanID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.unequipCrewSkin

- Kind: method
- Signature: (self, tmanInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.upgradeOptDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
}

### account_helpers.Inventory.Inventory.useCrewBook

- Kind: method
- Signature: (self, crewBookCD, crewBookCount, vehInvID, tmanInvID, groupID, groupSize, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.Inventory"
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
  "attribute_count": 50, 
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
  "attribute_count": 6, 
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
  "callable": true
}

### account_helpers.Inventory.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 21, 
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
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.range"
}

### account_helpers.Inventory.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.Inventory.range"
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
  "callable": true
}

### account_helpers.Inventory.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.Inventory.viewvalues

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

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 103 relationships.
