# gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:11Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CarouselEnvironment", 
    "VehicleSelectorCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment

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

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Kind: method
- Signature: (self, vehicles, isFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._callPopoverCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.selectVehicle

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment"
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta.setFilter

- Kind: method
- Signature: (self, id, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.CarouselEnvironment — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta.VehicleSelectorCarouselMeta — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:11Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 44 relationships.
