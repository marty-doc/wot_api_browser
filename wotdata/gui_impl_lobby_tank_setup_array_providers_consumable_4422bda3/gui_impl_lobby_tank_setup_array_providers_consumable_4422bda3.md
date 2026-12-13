# gui.impl.lobby.tank_setup.array_providers.consumable runtime API

- Module: gui.impl.lobby.tank_setup.array_providers.consumable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:02:38Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.array_providers.consumable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CLOSE_TAG", 
    "ConsumableDeviceProvider", 
    "ConsumableSlotModel", 
    "GUI_ITEM_TYPE", 
    "ItemHighlightTypes", 
    "OPEN_TAG", 
    "R", 
    "REQ_CRITERIA", 
    "VehicleBaseArrayProvider", 
    "backport", 
    "formatValueToColorTag"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.CLOSE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIsBuiltIn", 
    "getIsBuyMoreDisabled", 
    "getItemName", 
    "setDescription", 
    "setIsBuiltIn", 
    "setIsBuyMoreDisabled", 
    "setItemName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuiltIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuyMoreDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getItemName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuiltIn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuyMoreDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setItemName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.GUI_ITEM_TYPE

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

### gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.OPEN_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleBaseArrayProvider__hasUnfitItems", 
    "_fillBuyPrice", 
    "_fillBuyStatus", 
    "_fillStatus", 
    "_getCriteria", 
    "_getCurrentLayout", 
    "_getInstalledLayout", 
    "_getItemCriteria", 
    "_getSetupLayout", 
    "_getVehicle", 
    "_interactor", 
    "_isInstallAllowed", 
    "_mayInstall", 
    "createSlot", 
    "getItemsList", 
    "getUnfilteredItemsList", 
    "hasUnfitItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyPrice

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyStatus

- Kind: method
- Signature: (self, model, item, isInstalledOrMounted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getUnfilteredItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.hasUnfitItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.consumable.formatValueToColorTag

- Kind: function
- Signature: (value)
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

- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuiltIn (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.getItemName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuiltIn (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel.setItemName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.consumable.VehicleBaseArrayProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.consumable — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:38Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 49 relationships.
