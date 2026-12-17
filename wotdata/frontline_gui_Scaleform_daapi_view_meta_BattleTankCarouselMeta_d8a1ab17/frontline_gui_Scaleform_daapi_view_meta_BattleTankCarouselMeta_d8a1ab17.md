# frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:58Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 4, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/BattleTankCarouselMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.as_useExtendedCarouselS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/BattleTankCarouselMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.resetPlaylistAndFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/BattleTankCarouselMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta.setFilter

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/BattleTankCarouselMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateClanLocks

- Kind: method
- Signature: (self, vehicles, isFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "isFull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateEpicSeasonRent

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roomType", 
      "xpFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRankedBonusBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._CarouselEnvironment__updateRent

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._callPopoverCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "filterID", 
      "contexts", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "skipVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.applyFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitAutoSearchStarted

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.selectVehicle

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.setPopoverCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateHotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.CarouselEnvironment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "filterCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_environment.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:01:58Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
