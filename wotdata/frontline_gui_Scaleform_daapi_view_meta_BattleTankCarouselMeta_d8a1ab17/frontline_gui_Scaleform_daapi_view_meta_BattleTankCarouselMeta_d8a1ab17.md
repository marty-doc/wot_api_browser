# frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:44Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleTankCarouselMeta", 
    "CarouselEnvironment"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_scrollToSlotS", 
    "as_useExtendedCarouselS", 
    "resetPlaylistAndFilters", 
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_scrollToSlotS

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_useExtendedCarouselS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.resetPlaylistAndFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.setFilter

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment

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

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Kind: method
- Signature: (self, vehicles, isFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._callPopoverCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.selectVehicle

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCacheResync (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._callPopoverCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._getFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._initDataProvider (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._makeFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onConfigModelUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onServerSettingChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.blinkCounter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasEventVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onDequeued (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onEnqueued (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPlayerStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.resetFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.setPopoverCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateAvailability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateHotFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.filter (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.meta.CarouselEnvironmentMeta.CarouselEnvironmentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:58Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
