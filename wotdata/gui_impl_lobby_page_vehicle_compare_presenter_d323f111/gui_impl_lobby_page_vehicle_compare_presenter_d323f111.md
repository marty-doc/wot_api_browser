# gui.impl.lobby.page.vehicle_compare_presenter runtime API

- Module: gui.impl.lobby.page.vehicle_compare_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:28Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.vehicle_compare_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "VehicleCompareModel", 
    "VehicleComparePresenter", 
    "VehicleModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "fillVehicleModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache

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

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "getVehicles", 
    "getVehiclesType", 
    "setIsEnabled", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleComparePresenter__comparisonBasket", 
    "_VehicleComparePresenter__itemsCache", 
    "_VehicleComparePresenter__onCountChanged", 
    "_VehicleComparePresenter__updateIsEnabled", 
    "_VehicleComparePresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent"
}

### gui.impl.lobby.page.vehicle_compare_presenter.fillVehicleModel

- Kind: function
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

- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleCompareModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__onCountChanged (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._VehicleComparePresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleComparePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setType (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.VehicleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.vehicle_compare_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.vehicle_compare_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:53Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 86 relationships.
