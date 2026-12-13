# gui.Scaleform.daapi.view.meta.TankCarouselMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TankCarouselMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:06Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TankCarouselMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CarouselEnvironment", 
    "TankCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment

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

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Kind: method
- Signature: (self, vehicles, isFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._callPopoverCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.selectVehicle

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_rowCountS", 
    "as_scrollToSlotS", 
    "as_setSmallDoubleCarouselS", 
    "as_useExtendedCarouselS", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_rowCountS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_scrollToSlotS

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_setSmallDoubleCarouselS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_useExtendedCarouselS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyRentPromotion

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.getCarouselAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.restoreTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.selectTelecomRentalVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.setFilter

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.CarouselEnvironment — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_rowCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_setSmallDoubleCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:06Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 54 relationships.
