# gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment runtime API

- Module: gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:35Z
- Symbols: 398
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CarouselDataProvider", 
    "CarouselEnvironment", 
    "CarouselEnvironmentMeta", 
    "CarouselFilter", 
    "Configs", 
    "FilterSetupContext", 
    "GUI_ITEM_TYPE", 
    "IBattleSessionProvider", 
    "ICarouselEnvironment", 
    "IClanLockController", 
    "IEpicBattleMetaGameController", 
    "IGlobalListener", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IRentalsController", 
    "IS_KOREA", 
    "ISettingsCore", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "dependency", 
    "formatCountString", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "getButtonsAssetPath", 
    "i18n", 
    "makeTooltip", 
    "renewableSubscriptionsConfigSchema", 
    "settings_constants", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_CarouselDataProvider__resetSortedIndices", 
    "_CarouselDataProvider__updateCurrentVehicle", 
    "_addCriteria", 
    "_addVehicleItemsByCriteria", 
    "_battleRoyaleController", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_dispose", 
    "_filterByIndices", 
    "_getAdditionalItemsIndexes", 
    "_getCachedSortedIndices", 
    "_getCurrentVehicles", 
    "_getFilteredVehicles", 
    "_getFrontAdditionalItemsIndexes", 
    "_getSortedIndices", 
    "_getVehicleStats", 
    "_populate", 
    "_setBaseCriteria", 
    "_syncRandomStats", 
    "_updateVehicleItems", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "filter", 
    "findVehicleFilteredIndex", 
    "fini", 
    "getCurrentVehiclesCount", 
    "getRentPromotionVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasBattleRoyaleVehicles", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "pyGetSelectedIdx", 
    "selectVehicle", 
    "setShowStats", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__resetSortedIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addVehicleItemsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._filterByIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCachedSortedIndices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCurrentVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFilteredVehicles

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFrontAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getSortedIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._syncRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._updateVehicleItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.findVehicleFilteredIndex

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getRentPromotionVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasBattleRoyaleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.selectVehicle

- Kind: method
- Signature: (self, filteredIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.setShowStats

- Kind: method
- Signature: (self, showVehicleStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_CAROUSEL_FILTERS", 
    "_CarouselEnvironment__battleSession", 
    "_CarouselEnvironment__onCacheResync", 
    "_CarouselEnvironment__onCurrentVehicleChanged", 
    "_CarouselEnvironment__onVehicleBecomeElite", 
    "_CarouselEnvironment__onVehicleClientStateChanged", 
    "_CarouselEnvironment__updateClanLocks", 
    "_CarouselEnvironment__updateEpicSeasonRent", 
    "_CarouselEnvironment__updateIgrType", 
    "_CarouselEnvironment__updateRankedBonusBattles", 
    "_CarouselEnvironment__updateRent", 
    "_DISABLED_FILTERS", 
    "_callPopoverCallback", 
    "_dispose", 
    "_getFilters", 
    "_initDataProvider", 
    "_makeFilterVO", 
    "_onCarouselSettingsChange", 
    "_onConfigModelUpdated", 
    "_onServerSettingChanged", 
    "_populate", 
    "applyFilter", 
    "blinkCounter", 
    "clanLock", 
    "epicController", 
    "filter", 
    "formatCountVehicles", 
    "getCurrentVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "igrCtrl", 
    "itemsCache", 
    "lobbyContext", 
    "onDequeued", 
    "onEnqueued", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitPlayerStateChanged", 
    "rankedController", 
    "rentals", 
    "resetFilters", 
    "selectVehicle", 
    "setPopoverCallback", 
    "settingsCore", 
    "updateAvailability", 
    "updateHotFilters", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Kind: method
- Signature: (self, vehicles, isFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._callPopoverCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.selectVehicle

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_blinkCounterS", 
    "as_getDataProviderS", 
    "as_hideCounterS", 
    "as_initCarouselFilterS", 
    "as_setCarouselFilterS", 
    "as_setEnabledS", 
    "as_setInitDataS", 
    "as_showCounterS", 
    "resetFilters", 
    "selectVehicle", 
    "updateHotFilters"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_blinkCounterS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_getDataProviderS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_hideCounterS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_initCarouselFilterS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setCarouselFilterS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_showCounterS

- Kind: method
- Signature: (self, countText, isAttention)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.selectVehicle

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Kind: method
- Signature: (self, updateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__resetRoles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._saveToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.FilterSetupContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "applyFilter", 
    "blinkCounter", 
    "filter", 
    "formatCountVehicles", 
    "getCustomParams", 
    "hasCustomization", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "hasRoles", 
    "setPopoverCallback", 
    "setRowCount", 
    "updateHotFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.getCustomParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setRowCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IClanLockController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onClanLockUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IS_KOREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.formatCountString

- Kind: function
- Signature: (currentVehiclesCount, totalVehiclesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.getButtonsAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.setShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_blinkCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_getDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_hideCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_initCarouselFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setCarouselFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironmentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.FilterSetupContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.getCustomParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IClanLockController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getRoomType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController.getXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:35Z | runtime_introspection | Read-only REPL inventory: 398 symbols and 405 relationships.
