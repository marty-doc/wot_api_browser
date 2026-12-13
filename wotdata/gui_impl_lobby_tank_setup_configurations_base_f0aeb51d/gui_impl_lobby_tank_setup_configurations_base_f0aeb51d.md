# gui.impl.lobby.tank_setup.configurations.base runtime API

- Module: gui.impl.lobby.tank_setup.configurations.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:48Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.configurations.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "BuyPriceModelBuilder", 
    "DealPanelModel", 
    "IItemsCache", 
    "MONEY_UNDEFINED", 
    "SetupTabModel", 
    "TabsController", 
    "canBuyWithGoldExchange", 
    "dependency"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._createViewModel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController.getProvider

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder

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

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "GENERAL", 
    "REPAIR", 
    "_initialize", 
    "getCanAccept", 
    "getCanCancel", 
    "getDealType", 
    "getDemountKitsCount", 
    "getIsAutoRenewalEnabled", 
    "getIsDisabled", 
    "getShowEliteXp", 
    "getTotalItemsInStorage", 
    "getTotalItemsInstalled", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "setCanAccept", 
    "setCanCancel", 
    "setDealType", 
    "setDemountKitsCount", 
    "setIsAutoRenewalEnabled", 
    "setIsDisabled", 
    "setShowEliteXp", 
    "setTotalItemsInStorage", 
    "setTotalItemsInstalled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.price_model.PriceModel"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDealType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDemountKitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsAutoRenewalEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getShowEliteXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanAccept

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanCancel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDealType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDemountKitsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsAutoRenewalEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setShowEliteXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInstalled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.DealPanelModel"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache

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

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getNewItemsCount", 
    "setName", 
    "setNewItemsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getNewItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

### gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setNewItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.SetupTabModel"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.createTabModels

- Kind: method
- Signature: (self, tabsArray, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.isVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.setVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModel

- Kind: method
- Signature: (self, tabName, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModels

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.base.TabsController"
}

### gui.impl.lobby.tank_setup.configurations.base.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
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

- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getCanCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDealType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getShowEliteXp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.getTotalItemsInstalled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setCanCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDealType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsAutoRenewalEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setShowEliteXp (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.DealPanelModel.setTotalItemsInstalled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.DealPanelModel — INHERITS → gui.impl.gen.view_models.common.price_model.PriceModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.SetupTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.SetupTabModel.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.SetupTabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController._getTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.createTabModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.isVisited (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.setVisited (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.base.TabsController.updateTabModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.configurations.base.TabsController.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.base.TabsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.base — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:49Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 60 relationships.
