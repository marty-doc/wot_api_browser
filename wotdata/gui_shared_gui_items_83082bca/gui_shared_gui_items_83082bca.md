# gui.shared.gui_items runtime API

- Module: gui.shared.gui_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:03Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.shared.gui_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ACTION_ENTITY_ITEM", 
    "AGGREGATE_TO_SINGLE_TYPE_KPI_MAP", 
    "CLAN_LOCK", 
    "CONST_CONTAINER", 
    "CREW_SKILL_TO_KPI_NAME_MAP", 
    "Currency", 
    "EQUIPMENT_TYPES", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiItemsFactory", 
    "ITEM_TYPE_INDICES", 
    "ITEM_TYPE_NAMES", 
    "ItemsCollection", 
    "KPI", 
    "R", 
    "TYPE_CHECKING", 
    "Tankman", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "Vehicle", 
    "_logger", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "badge", 
    "checkForTags", 
    "collectKpi", 
    "crew_book", 
    "crew_skin", 
    "customization", 
    "data", 
    "dependency", 
    "dossier", 
    "factories", 
    "fitting_item", 
    "formatMoneyError", 
    "getItemIconName", 
    "getItemTypeID", 
    "getKpiFormatDescription", 
    "getKpiValueString", 
    "getNiceNumberFormat", 
    "getTypeOfCompactDescr", 
    "getVehicleComponentsByType", 
    "getVehicleParameterText", 
    "getVehicleSuitablesByType", 
    "gui_item", 
    "gui_item_economics", 
    "isItemVehicleHull", 
    "items_actions", 
    "kpiAddEnding", 
    "kpiFormatNoSignValue", 
    "kpiFormatValue", 
    "kpiFormatValueRange", 
    "logging", 
    "loot_box", 
    "marker_items", 
    "mergeAggregateKpi", 
    "processors", 
    "tankman_skill", 
    "vehicle_adjusters", 
    "vehicle_equipment", 
    "vehicle_helpers", 
    "vehicle_mechanics", 
    "vehicle_modules", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.ACTION_ENTITY_ITEM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIONS_SECTION_NAME", 
    "ACTION_NAME_IDX", 
    "ACTION_STEP_IDX", 
    "AFFECTED_ACTIONS_IDX", 
    "ENTITIES_SECTION_NAME", 
    "STEPS_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.CLAN_LOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.shared.gui_items.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

### gui.shared.gui_items.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.shared.gui_items.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Currency"
}

### gui.shared.gui_items.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Currency"
}

### gui.shared.gui_items.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Currency"
}

### gui.shared.gui_items.EQUIPMENT_TYPES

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

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.GUI_ITEM_TYPE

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

### gui.shared.gui_items.IGuiItemsFactory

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

### gui.shared.gui_items.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.ITEM_TYPE_INDICES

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

### gui.shared.gui_items.ItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.gui_items.ItemsCollection.filter

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.ItemsCollection"
}

### gui.shared.gui_items.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.shared.gui_items.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

### gui.shared.gui_items.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.gui_items._logger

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

### gui.shared.gui_items.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.collectKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.formatMoneyError

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getItemIconName

- Kind: function
- Signature: (itemName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getKpiFormatDescription

- Kind: function
- Signature: (kpi)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getKpiValueString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getNiceNumberFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getVehicleComponentsByType

- Kind: function
- Signature: (vehicle, itemTypeIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getVehicleParameterText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.getVehicleSuitablesByType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.isItemVehicleHull

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.kpiAddEnding

- Kind: function
- Signature: (kpiName, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.kpiFormatNoSignValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.kpiFormatValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.kpiFormatValueRange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.mergeAggregateKpi

- Kind: function
- Signature: (aggregateKpi)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.viewvalues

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

- gui.shared.gui_items.ACTION_ENTITY_ITEM — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Currency — DECLARES_METHOD → gui.shared.gui_items.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.Currency — DECLARES_METHOD → gui.shared.gui_items.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.Currency — DECLARES_METHOD → gui.shared.gui_items.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.ItemsCollection — DECLARES_METHOD → gui.shared.gui_items.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.gui_items.ItemsCollection — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.KPI — DECLARES_METHOD → gui.shared.gui_items.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.KPI — DECLARES_METHOD → gui.shared.gui_items.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.isDebuff (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.isPositive (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.name (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.situational (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.specValue (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.type (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.value (Runtime property descriptor)
- gui.shared.gui_items.KPI — DECLARES_PROPERTY → gui.shared.gui_items.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.gui_items.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.gui_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.artefacts (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.badge (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.crew_book (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.crew_skin (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.customization (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.data (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.dossier (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.factories (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.fitting_item (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.gui_item (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.gui_item_economics (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.items_actions (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.loot_box (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.marker_items (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.processors (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.tankman_skill (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.vehicle_equipment (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.vehicle_helpers (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.vehicle_mechanics (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → gui.shared.gui_items.vehicle_modules (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:03Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 85 relationships.
