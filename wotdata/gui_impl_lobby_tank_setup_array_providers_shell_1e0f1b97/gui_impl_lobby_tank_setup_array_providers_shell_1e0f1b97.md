# gui.impl.lobby.tank_setup.array_providers.shell runtime API

- Module: gui.impl.lobby.tank_setup.array_providers.shell
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:47Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.array_providers.shell

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE_SHELL_PARAMETERS", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "ShellProvider", 
    "ShellSlotModel", 
    "TankSetupGroupsId", 
    "VehicleBaseArrayProvider", 
    "chain", 
    "createShellSpecificationModel", 
    "dependency", 
    "getMechanicParameters", 
    "getShellParameters"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_fillSpecification", 
    "_itemsCache", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider._fillSpecification

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBuyCount", 
    "getCount", 
    "getSpecifications", 
    "getSpecificationsType", 
    "getTotalPriceType", 
    "getType", 
    "setBuyCount", 
    "setCount", 
    "setSpecifications", 
    "setType", 
    "totalPrice"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getBuyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecificationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getTotalPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setBuyCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setSpecifications

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.totalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.shell.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider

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

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyPrice

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyStatus

- Kind: method
- Signature: (self, model, item, isInstalledOrMounted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getUnfilteredItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.hasUnfitItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider"
}

### gui.impl.lobby.tank_setup.array_providers.shell.chain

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

### gui.impl.lobby.tank_setup.array_providers.shell.createShellSpecificationModel

- Kind: function
- Signature: (paramName, parameters, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.array_providers.shell.getMechanicParameters

- Kind: function
- Signature: (mechanic, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.array_providers.shell.getShellParameters

- Kind: function
- Signature: (vehicle, shell)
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

- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getBuyCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getSpecificationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getTotalPriceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.getType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setBuyCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setSpecifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.setType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel.totalPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.shell.ShellSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.shell.VehicleBaseArrayProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.shell — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:44Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 53 relationships.
