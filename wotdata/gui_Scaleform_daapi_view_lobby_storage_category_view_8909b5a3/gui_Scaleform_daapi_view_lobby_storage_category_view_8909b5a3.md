# gui.Scaleform.daapi.view.lobby.storage.category_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.category_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:50Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.category_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseCategoryView", 
    "BaseStorageCategoryViewMeta", 
    "DAAPIDataProvider", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IStorageNovelty", 
    "InventoryCategoryView", 
    "NOVELTY_OBJECTS", 
    "REQ_CRITERIA", 
    "StorageDataProvider", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "storage_helpers", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCategoryView__playSound", 
    "_createDataProvider", 
    "_dispose", 
    "_formatCountString", 
    "_formatTotalCountString", 
    "_goodiesCache", 
    "_itemsCache", 
    "_makeFilterWarningVO", 
    "_makeFilterWarningVOWithIcon", 
    "_populate", 
    "_update", 
    "playInfoSound", 
    "scrolledToBottom", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._BaseCategoryView__playSound

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatCountString

- Kind: method
- Signature: (self, currentItemsCount, totalItemsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatTotalCountString

- Kind: method
- Signature: (self, totalItemsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVO

- Kind: method
- Signature: (self, label, btnLabel, btnTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVOWithIcon

- Kind: method
- Signature: (self, label, iconSource, btnLabel, btnTooltip, smallIcon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.playInfoSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_getCardsDPS", 
    "as_scrollToItemS", 
    "as_showDummyScreenS", 
    "as_showFilterWarningS", 
    "playInfoSound", 
    "scrolledToBottom", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_getCardsDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_scrollToItemS

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showDummyScreenS

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showFilterWarningS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.playInfoSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_dispose", 
    "buildList", 
    "clearItemWrapper", 
    "collection", 
    "emptyItem", 
    "lengthHandler", 
    "pyLength", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "refresh", 
    "requestItemAtHandler", 
    "requestItemRangeHandler", 
    "setItemWrapper"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.buildList

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.clearItemWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.lengthHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemRangeHandler

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.setItemWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.IStorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getInvVehicleCriteria", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getItemTypeIDs", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_inventoryUpdatesCallback", 
    "_populate", 
    "_update", 
    "containItemType", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getInvVehicleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._inventoryUpdatesCallback

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.containItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "fini"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.buildList

- Kind: method
- Signature: (self, itemsVoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.category_view.viewvalues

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

- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._BaseCategoryView__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatCountString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._formatTotalCountString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._makeFilterWarningVOWithIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.playInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView — INHERITS → gui.Scaleform.daapi.view.meta.BaseStorageCategoryViewMeta.BaseStorageCategoryViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_getCardsDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_scrollToItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showDummyScreenS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.as_showFilterWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.playInfoSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.BaseStorageCategoryViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.clearItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.lengthHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.requestItemRangeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.setItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.DAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.IStorageNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getItemTypeIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._inventoryUpdatesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.category_view — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.category_view — IMPORTS → gui.Scaleform.daapi.view.lobby.storage.storage_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.category_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.category_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:50Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 92 relationships.
