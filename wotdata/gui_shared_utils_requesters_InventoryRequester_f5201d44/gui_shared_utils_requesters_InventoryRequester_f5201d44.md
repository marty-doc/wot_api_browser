# gui.shared.utils.requesters.InventoryRequester runtime API

- Module: gui.shared.utils.requesters.InventoryRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:45Z
- Symbols: 146
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.InventoryRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "C11N_PROGRESS_LEVEL_IDX", 
    "C11N_PROGRESS_PROGRESS_IDX", 
    "C11N_PROGRESS_VALUE_IDX", 
    "CustomizationInvData", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "GUI_ITEM_TYPE", 
    "IInventoryRequester", 
    "InventoryRequester", 
    "LOG_DEBUG", 
    "SkinInvData", 
    "UNBOUND_VEH_KEY", 
    "VEHICLE_NO_INV_ID", 
    "VehicleState", 
    "VehiclesPostProgression", 
    "_DUMMY_VEH_POST_PROGRESSION", 
    "absolute_import", 
    "activeInNationGroup", 
    "defaultdict", 
    "getTypeOfCompactDescr", 
    "iteritems", 
    "iterkeys", 
    "listvalues", 
    "makeIntCompactDescrByID", 
    "map", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "print_function", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_LEVEL_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_PROGRESS_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_VALUE_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.InventoryRequester.CustomizationInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.EXT_DATA_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.InventoryRequester.EXT_DATA_SLOT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.InventoryRequester.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getCacheValue", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedOnVehicleCount

- Kind: method
- Signature: (self, itemCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedVehicles

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemsNoveltyCounters

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionData

- Kind: method
- Signature: (self, itemIntCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nSerialNumber

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getCacheValue

- Kind: method
- Signature: (self, key, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getDynSlotTypeID

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getFreeSlots

- Kind: method
- Signature: (self, vehiclesSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInvIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemData

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemsData

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getIventoryVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getOutfitData

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getTankmanData

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehExtData

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgression

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgressionFeaturesListByCD

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehicleData

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.initC11nItemsNoveltyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.invalidateItem

- Kind: method
- Signature: (self, itemTypeID, invIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "CUSTOMIZATION_PROGRESS_DATA", 
    "ITEM_DATA", 
    "OUTFIT_DATA", 
    "TMAN_DATA", 
    "VEH_DATA", 
    "_InventoryRequester__getC11nItemNoveltyDataForVehicle", 
    "_InventoryRequester__getCrewSkinsData", 
    "_InventoryRequester__getCustomizationsData", 
    "_InventoryRequester__getItemsData", 
    "_InventoryRequester__getMaker", 
    "_InventoryRequester__getNewCustomizationsItemsData", 
    "_InventoryRequester__getTankmanData", 
    "_InventoryRequester__getTankmenData", 
    "_InventoryRequester__getVehiclesData", 
    "_InventoryRequester__makeItem", 
    "_InventoryRequester__makeOutfit", 
    "_InventoryRequester__makeSimpleItem", 
    "_InventoryRequester__makeTankman", 
    "_InventoryRequester__makeVehicle", 
    "_InventoryRequester__updateC11nProgressionDataForItem", 
    "_requestCache", 
    "_response", 
    "clear", 
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IInventoryRequester"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCrewSkinsData

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCustomizationsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getItemsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getMaker

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmanData

- Kind: method
- Signature: (self, tankmanItemsData, invID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getVehiclesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeOutfit

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeSimpleItem

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedOnVehicleCount

- Kind: method
- Signature: (self, itemCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedVehicles

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemsNoveltyCounters

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionData

- Kind: method
- Signature: (self, itemIntCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nSerialNumber

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getDynSlotTypeID

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getFreeSlots

- Kind: method
- Signature: (self, vehiclesSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInvIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemData

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemsData

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getIventoryVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getOutfitData

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getTankmanData

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehExtData

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgression

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgressionFeaturesListByCD

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehicleData

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.initC11nItemsNoveltyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.invalidateItem

- Kind: method
- Signature: (self, itemTypeID, invIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

### gui.shared.utils.requesters.InventoryRequester.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.UNBOUND_VEH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.InventoryRequester.VEHICLE_NO_INV_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ROOT_KEY", 
    "_VehiclesPostProgression__data", 
    "_VehiclesPostProgression__dataW", 
    "_storage", 
    "_storageW", 
    "clean", 
    "getDefaultStorage", 
    "getVehicleFeaturesList", 
    "getVehicleState", 
    "removeVehicleState", 
    "setVehicleState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storageW

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.clean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getDefaultStorage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleFeaturesList

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleState

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.removeVehicleState

- Kind: method
- Signature: (self, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.setVehicleState

- Kind: method
- Signature: (self, vehTypeCD, vehicleState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

### gui.shared.utils.requesters.InventoryRequester.activeInNationGroup

- Kind: function
- Signature: (flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.defaultdict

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
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.iterkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.map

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
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.InventoryRequester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.InventoryRequester.viewvalues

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

- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.CustomizationInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCrewSkinsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCustomizationsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getMaker (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmenData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getVehiclesData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeTankman (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester — INHERITS → skeletons.gui.shared.utils.requesters.IInventoryRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.SkinInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.addFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.addUnlock (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.clean (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.getDefaultState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.getPair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.hasFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.isEmpty (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.isUnlocked (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.removeFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.removePair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.removeUnlock (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.setPair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.toActionCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.toRawData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehicleState.features (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehicleState.pairs (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehicleState.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.clean (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getDefaultStorage (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleFeaturesList (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.removeVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_METHOD → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.setVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storage (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — DECLARES_PROPERTY → gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storageW (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:45Z | runtime_introspection | Read-only REPL inventory: 146 symbols and 132 relationships.
