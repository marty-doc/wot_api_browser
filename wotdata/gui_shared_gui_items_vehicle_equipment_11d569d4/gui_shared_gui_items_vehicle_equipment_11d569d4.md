# gui.shared.gui_items.vehicle_equipment runtime API

- Module: gui.shared.gui_items.vehicle_equipment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:19Z
- Symbols: 309
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_equipment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "DEFAULT_LAYOUT_CAPACITY", 
    "EMPTY_INVENTORY_DATA", 
    "EMPTY_ITEM", 
    "EQUIPMENT_TYPES", 
    "GROUP_ID_BY_FEATURE", 
    "GROUP_ID_BY_LAYOUT", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiItemsFactory", 
    "ITEM_TYPES", 
    "LAYOUT_ITEM_SIZE", 
    "LayoutIterator", 
    "OptDeviceSlotData", 
    "SETUPS_FEATURES", 
    "SUPPORT_EXT_DATA_FEATURES", 
    "SWITCH_LAYOUT_CAPACITY", 
    "SoftException", 
    "SupplySlot", 
    "TANK_SETUP_GROUPS", 
    "TankSetupLayouts", 
    "VehicleDescriptor", 
    "VehicleEquipment", 
    "ZERO_COMP_DESCR", 
    "_BattleAbilitesEquipment", 
    "_BattleAbilitiesCollector", 
    "_BattleBoostersCollector", 
    "_ConsumablesCollector", 
    "_Equipment", 
    "_EquipmentCollector", 
    "_EquipmentSetupLayout", 
    "_EquipmentsSetupGroups", 
    "_ExpendableCollector", 
    "_ExpendableEquipment", 
    "_OptDevicesCollector", 
    "_OptDevicesEquipment", 
    "_ShellsCollector", 
    "_ShellsEquipment", 
    "_ShellsSetupLayout", 
    "_logger", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "first", 
    "getLayoutCapacity", 
    "listvalues", 
    "logging", 
    "range", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.shared.gui_items.vehicle_equipment.DEFAULT_LAYOUT_CAPACITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_equipment.EMPTY_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.shared.gui_items.vehicle_equipment.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.shared.gui_items.vehicle_equipment.GUI_ITEM_TYPE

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

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.gui_items.vehicle_equipment.LAYOUT_ITEM_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_equipment.LayoutIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment.LayoutIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.LayoutIterator"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OptDeviceSlotInfo(item, isDynamic)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDynamic", 
    "item"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OptDeviceSlotInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OptDeviceSlotInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.isDynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.SUPPORT_EXT_DATA_FEATURES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.vehicle_equipment.SWITCH_LAYOUT_CAPACITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_equipment.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "checkSlotCompatibility", 
    "getSubType", 
    "initSlot", 
    "itemType", 
    "makeCompactDescr", 
    "parseCompactDescr", 
    "readFromSection", 
    "slotID", 
    "tags"
  ], 
  "bases": [
    "items.components.supply_slot_categories.CategoriesHolder"
  ]
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot._checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot._readMeta

- Kind: method
- Signature: (self, metaSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.checkSlotCompatibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.getSubType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.initSlot

- Kind: method
- Signature: (slotSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.makeCompactDescr

- Kind: method
- Signature: (itemTypeID, idxWithinItemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.parseCompactDescr

- Kind: method
- Signature: (compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.SupplySlot.readFromSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

### gui.shared.gui_items.vehicle_equipment.TankSetupLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehicleEquipment__battleAbilities", 
    "_VehicleEquipment__battleBoosters", 
    "_VehicleEquipment__consumables", 
    "_VehicleEquipment__optDevices", 
    "_VehicleEquipment__setupLayouts", 
    "_VehicleEquipment__shells", 
    "battleAbilities", 
    "battleBoosters", 
    "consumables", 
    "optDevices", 
    "setupLayouts", 
    "shells"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.ZERO_COMP_DESCR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createItem", 
    "_getItemData", 
    "getIntCDs"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
  ]
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._createItem

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment.getIntCDs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_equipmentClazz", 
    "_expendableType", 
    "_getSupplySlots", 
    "_guiItemType", 
    "_parse", 
    "setInstalled", 
    "setLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._equipmentClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._expendableType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._getSupplySlots

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._parse

- Kind: method
- Signature: (self, vehDescr, capacity, invData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setInstalled

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setLayout

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_expendableType", 
    "_guiItemType", 
    "_invType", 
    "_layoutType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._expendableType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._invType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._layoutType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ConsumablesCollector__getInvData", 
    "_ConsumablesCollector__parseEqs", 
    "_expendableType", 
    "_guiItemType", 
    "_invType", 
    "_layoutType", 
    "_parse"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__getInvData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__parseEqs

- Kind: method
- Signature: (eqsInvData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._expendableType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._invType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._layoutType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._parse

- Kind: method
- Signature: (self, vehDescr, capacity, invData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_Equipment__capacity", 
    "_Equipment__guiItemType", 
    "_createItem", 
    "_getIntCD", 
    "_getItemData", 
    "_proxy", 
    "_storage", 
    "_validateIndex", 
    "_validateType", 
    "clear", 
    "containsIntCD", 
    "copy", 
    "getCapacity", 
    "getIntCDs", 
    "getItems", 
    "getStorage", 
    "index", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment._Equipment._createItem

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment._getIntCD

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment._validateIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment._validateType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.containsIntCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.getCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.getIntCDs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.getStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.index

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._Equipment.swap

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_EquipmentCollector__setupGroupID", 
    "_EquipmentCollector__setupLayouts", 
    "_EquipmentCollector__slots", 
    "_equipmentClazz", 
    "_equipmentSetupClazz", 
    "_getCapacity", 
    "_getSupplySlots", 
    "_guiItemType", 
    "_installed", 
    "_itemType", 
    "_layout", 
    "_layoutType", 
    "_parse", 
    "_proxy", 
    "_readSlots", 
    "_vehDescr", 
    "installed", 
    "layout", 
    "layoutCapacity", 
    "setByOther", 
    "setInstalled", 
    "setLayout", 
    "setupLayouts", 
    "slots", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._EquipmentCollector__setupGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentSetupClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getCapacity

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getSupplySlots

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._itemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._layoutType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._parse

- Kind: method
- Signature: (self, vehDescr, capacity, invData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._readSlots

- Kind: method
- Signature: (self, supplySlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.installed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layoutCapacity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setByOther

- Kind: method
- Signature: (self, collector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setInstalled

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setLayout

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.slots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.swap

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_EquipmentSetupLayout__capacity", 
    "_EquipmentSetupLayout__groupID", 
    "_EquipmentSetupLayout__layoutCapacity", 
    "_EquipmentSetupLayout__layoutIdx", 
    "_EquipmentSetupLayout__setups", 
    "_EquipmentSetupLayout__slotsCapacity", 
    "_getIntCD", 
    "addSetup", 
    "capacity", 
    "containsIntCD", 
    "getIntCDs", 
    "getUniqueItems", 
    "groupID", 
    "hasAlternativeItems", 
    "isInOtherLayout", 
    "isInSetup", 
    "layoutIndex", 
    "setLayoutIndex", 
    "setSetups", 
    "setupByIndex", 
    "setups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._EquipmentSetupLayout__layoutCapacity

- Kind: method
- Signature: (self, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._getIntCD

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.addSetup

- Kind: method
- Signature: (self, idx, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.capacity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.containsIntCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getIntCDs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getUniqueItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.hasAlternativeItems

- Kind: method
- Signature: (self, setupIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInOtherLayout

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInSetup

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.layoutIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setLayoutIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setSetups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setupByIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_EquipmentsSetupGroups__capacity", 
    "_groups", 
    "_parse", 
    "getGroupCapacity", 
    "getLayoutIndex", 
    "getNextLayoutIndex", 
    "groups", 
    "setGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups._parse

- Kind: method
- Signature: (self, invData, postProgressionFeatures, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getGroupCapacity

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getLayoutIndex

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getNextLayoutIndex

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.groups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.setGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_equipmentClazz", 
    "_expendableType", 
    "_itemType", 
    "_readSlots"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._equipmentClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._expendableType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._itemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._readSlots

- Kind: method
- Signature: (self, supplySlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExpendableEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._createItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_OptDevicesCollector__getDynSlotTypeIdx", 
    "_dynSlotType", 
    "_dynSlotTypeIdx", 
    "_dynSlotTypeOptions", 
    "_equipmentClazz", 
    "_guiItemType", 
    "_itemType", 
    "_layoutType", 
    "_parse", 
    "dynSlotType", 
    "dynSlotTypeIdx", 
    "dynSlotTypeOptions", 
    "getSlot", 
    "isSlotHasDynamicSpecialization"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._OptDevicesCollector__getDynSlotTypeIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._equipmentClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._itemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._layoutType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._parse

- Kind: method
- Signature: (self, vehDescr, capacity, invData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.getSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.isSlotHasDynamicSpecialization

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OptDevicesEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._createItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ShellsCollector__fixSize", 
    "_ShellsCollector__getDefaultShellsLayout", 
    "_ShellsCollector__itemsFactory", 
    "_ShellsCollector__parseInstalled", 
    "_ShellsCollector__parseLayout", 
    "_equipmentClazz", 
    "_equipmentSetupClazz", 
    "_guiItemType", 
    "_itemType", 
    "_layoutType", 
    "_parse", 
    "getShellsCount", 
    "setInstalled", 
    "setLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__fixSize

- Kind: method
- Signature: (parsed, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__getDefaultShellsLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseInstalled

- Kind: method
- Signature: (self, installed, shellsLayout, vehDescr, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseLayout

- Kind: method
- Signature: (self, shellsInvLayout, vehDescr, capacity, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentSetupClazz

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._guiItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._itemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._layoutType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._parse

- Kind: method
- Signature: (self, vehDescr, capacity, invData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.getShellsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.setInstalled

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.setLayout

- Kind: method
- Signature: (self, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShellsEquipment__itemsFactory", 
    "_createItem", 
    "_getIntCD", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._createItem

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getIntCD

- Kind: method
- Signature: (self, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getItemData

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellsSetupLayout__hasAlternativeAmmo", 
    "ammoLoaded", 
    "ammoLoadedInOtherSetups", 
    "getUniqueItems", 
    "hasAlternativeItems", 
    "isAmmoFull", 
    "isAmmoNotFull"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout._ShellsSetupLayout__hasAlternativeAmmo

- Kind: method
- Signature: (self, setupIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoaded

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoadedInOtherSetups

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.getUniqueItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.hasAlternativeItems

- Kind: method
- Signature: (self, setupIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoFull

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoNotFull

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

### gui.shared.gui_items.vehicle_equipment._logger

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

### gui.shared.gui_items.vehicle_equipment.chain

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

### gui.shared.gui_items.vehicle_equipment.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.vehicle_equipment.getLayoutCapacity

- Kind: function
- Signature: (invData, layout, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.vehicle_equipment.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.vehicle_equipment.range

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

### gui.shared.gui_items.vehicle_equipment.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

### gui.shared.gui_items.vehicle_equipment.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.vehicle_equipment.viewvalues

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

- gui.shared.gui_items.vehicle_equipment.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.LayoutIterator — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.LayoutIterator.next (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.LayoutIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._asdict (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._make (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._replace (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.isDynamic (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.item (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot._checkSlotCompatibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot._readMeta (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.checkSlotCompatibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.getSubType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.initSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.makeCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.parseCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.SupplySlot.readFromSection (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot — INHERITS → items.components.supply_slot_categories.CategoriesHolder (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.TankSetupLayouts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getCost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getDevices (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getShot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTag (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installModifications (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.prerequisites (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurst (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasCharge (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHealth (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.modifications (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.objectSlots (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.role (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.consumables (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.optDevices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.VehicleEquipment.shells (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._ExpendableEquipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._getSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._ExpendableCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._invType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__getInvData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__parseEqs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._invType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._ExpendableCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._EquipmentCollector__setupGroupID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentSetupClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector._readSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setByOther (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.swap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.installed (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layout (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layoutCapacity (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentCollector.slots (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._EquipmentSetupLayout__layoutCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.addSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.containsIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getUniqueItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.hasAlternativeItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setSetups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setupByIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.capacity (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.groupID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.layoutIndex (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setups (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getGroupCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getNextLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.setGroups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.groups (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment._validateIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment._validateType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.containsIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.copy (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.getCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.getItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.index (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._Equipment.swap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._Equipment.getStorage (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._Equipment — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableCollector._readSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._OptDevicesCollector__getDynSlotTypeIdx (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.getSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.isSlotHasDynamicSpecialization (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeIdx (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeOptions (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__fixSize (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__getDefaultShellsLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentSetupClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector.getShellsCount (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector — INHERITS → gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment — INHERITS → gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout._ShellsSetupLayout__hasAlternativeAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoaded (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoadedInOtherSetups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.getUniqueItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.hasAlternativeItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoNotFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout — INHERITS → gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.range.count (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_METHOD → gui.shared.gui_items.vehicle_equipment.range.index (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.range.start (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.range.step (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_equipment.range.stop (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:19Z | runtime_introspection | Read-only REPL inventory: 309 symbols and 302 relationships.
